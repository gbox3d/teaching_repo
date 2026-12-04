"""하네스에 Ollama 모델을 끼워 14주차 채점기로 재고, 잃은 점수를 실패 종류별로 나눈다.
채점은 shared.evaluation.evaluate가 그대로 한다. 이 모듈은 모델 바꿔 끼우기와 결과 읽기를 더한다."""

import json
import sys
from datetime import datetime

from botkit.data import check, load_set
from botkit.harness import check_harness, harness_digest
from botkit.ollama import fetch, loaded_models, registered_models, tagged, unload_models
from shared import configure_utf8
from shared.evaluation import QUESTION_TIMEOUT, WARMUP_TIMEOUT, evaluate

RESPONSE_WIDTH = 160  # 문항별 응답·오류와 실패한 문항의 질문은 이 글자 수까지만 보여 준다.

# 실패 종류. 표는 이 순서로 출력한다.
STATUS_KINDS = {"timeout": "시간 초과", "error": "실행 오류", "invalid_response": "형식 오류"}
KINDS = (*STATUS_KINDS.values(), "답변 불가인데 답함", "답할 수 있는데 거절",
         "사실 누락·불필요한 답", "출처 누락·불필요한 출처")


def evaluate_model(model: str, questions: list, answers: list, on_result=None) -> dict:
    """하네스(student_bot)의 MODEL을 model로 바꿔 문항 세트를 잰다.
    같은 형식의 다른 문항(예: 강의자의 비공개 문항)도 이 함수에 그대로 넣어 잰다.
    이 프로세스는 하네스를 import하지 않는다. 하네스는 워커 프로세스 안에서만 실행된다."""
    try:
        unloaded = unload_models()  # 모델을 새로 올린 상태에서 재야 실행마다 조건이 같다.
    except OSError:
        unloaded = []  # Ollama에 연결하지 못하면 문항마다 실행 오류로 기록된다.
    if unloaded:
        print(f"같은 상태에서 재려고 Ollama에 올라가 있던 모델을 내렸습니다: {', '.join(unloaded)}", flush=True)
    command = [sys.executable, "-u", "-m", "botkit.worker", model]
    report = evaluate(questions, answers, worker_command=command, on_result=on_result)
    # 평가 전에 모델을 모두 내렸으므로, 지금 올라가 있는 모델이 하네스가 실제로 부른 모델이다.
    try:
        report["loaded_models"] = loaded_models()
    except OSError:
        report["loaded_models"] = None
    if report["loaded_models"] is not None and tagged(model) not in report["loaded_models"]:
        print(f"경고: 평가 뒤 Ollama에 올라가 있는 모델 목록에 지정한 모델이 없습니다: {model} "
              f"(올라가 있는 모델: {', '.join(report['loaded_models']) or '없음'}). "
              "하네스의 answer()가 부를 때마다 전역 MODEL을 읽는지 확인하세요.", flush=True)
    return report


def lost_points(row: dict) -> dict[str, float]:
    """채점 결과 한 행이 잃은 점수(100 - score)를 실패 종류에 나눈다. 다시 채점하지 않는다."""
    lost = 100 - row["score"]
    if row["status"] != "ok":
        return {STATUS_KINDS[row["status"]]: lost}
    if lost <= 0:
        return {}
    if row["gold"]["abstain"]:
        return {"답변 불가인데 답함": lost}
    if row["response"]["abstain"]:
        return {"답할 수 있는데 거절": lost}
    if row["subscores"]["answer_f1"] == 0:
        # 맞힌 사실이 없으면 출처 점수도 0이 되므로 잃은 점수를 모두 사실 쪽에 둔다.
        return {"사실 누락·불필요한 답": lost}
    parts = {"사실 누락·불필요한 답": 80 - row["subscores"]["answer_points"],
             "출처 누락·불필요한 출처": 20 - row["subscores"]["source_points"]}
    return {kind: points for kind, points in parts.items() if points > 1e-9}


def failure_table(results: list) -> list[tuple[str, list, float]]:
    """종류마다 (종류, 문항 id 목록, 잃은 점수 합)을 KINDS 순서로 돌려준다."""
    ids = {kind: [] for kind in KINDS}
    lost = dict.fromkeys(KINDS, 0.0)
    for row in results:
        for kind, points in lost_points(row).items():
            ids[kind].append(row["id"])
            lost[kind] += points
    return [(kind, ids[kind], lost[kind]) for kind in KINDS]


def shorten(text: str) -> str:
    return text if len(text) <= RESPONSE_WIDTH else text[:RESPONSE_WIDTH] + "..."


def print_result(row: dict) -> None:
    lost = lost_points(row)
    failures = ", ".join(f"{kind} -{points:.2f}" for kind, points in lost.items())
    print(f"[{row['id']}] {row['category']}  점수 {row['score']:.2f}  status={row['status']}"
          f"  실패: {failures or '없음'}")
    if lost:  # 실패한 문항은 질문과 정답도 보여 준다. 같은 질문을 uv run chat에 넣어 다시 볼 때 쓴다.
        gold = row["gold"]
        expected = "답변 불가" if gold["abstain"] else json.dumps(
            {"answers": [group[0] for group in gold["expected"]], "sources": gold["sources"]}, ensure_ascii=False)
        print("    질문", shorten(" ".join(row["question"].split())))
        print("    정답", shorten(expected))
    print("    응답", shorten(json.dumps(row["response"], ensure_ascii=False)), flush=True)
    if row["error"]:
        print("    오류", shorten(" ".join(row["error"].split())), flush=True)


def print_summary(report: dict) -> None:
    print(f"\n모델 준비 {len(report['warmups'])}회:", ", ".join(w["status"] for w in report["warmups"]))
    for category, values in report["categories"].items():
        mean = values["mean_score"]
        label = f"{mean:.2f}" if mean is not None else "해당 문항 없음"
        print(f"{category}: {values['count']}문항, 평균 {label}")
    print(f"전체 {report['total']}문항 평균: {report['mean_score']:.2f}/100")


def print_failures(report: dict) -> None:
    total = report["total"]
    print(f"\n실패 종류 표 (전체 평균에서 빠진 점수 = 잃은 점수 합 / 전체 {total}문항)")
    print("| 종류 | 문항 수 | 문항 id | 잃은 점수 합 | 전체 평균에서 빠진 점수 |")
    print("|---|---:|---|---:|---:|")
    missing = 0.0
    for kind, ids, lost in failure_table(report["results"]):
        missing += lost / total
        print(f"| {kind} | {len(ids)} | {', '.join(ids) or '-'} | {lost:.2f} | {lost / total:.2f} |")
    mean = report["mean_score"]
    print(f"빠진 점수 합 {missing:.2f} + 전체 평균 {mean:.2f} = {missing + mean:.2f}")


def print_comparison(set_name: str, reports: dict[str, dict]) -> None:
    total = next(iter(reports.values()))["total"]
    print(f"\n비교 표 ({set_name} {total}문항, 100점 만점)")
    print("| 모델 | 전체 | fact | composite | unknown | 형식 오류 문항 |")
    print("|---|---:|---:|---:|---:|---:|")
    for model, report in reports.items():
        means = [report["mean_score"]] + [report["categories"][name]["mean_score"]
                                         for name in ("fact", "composite", "unknown")]
        cells = " | ".join("-" if mean is None else f"{mean:.2f}" for mean in means)
        invalid = sum(row["status"] == "invalid_response" for row in report["results"])
        print(f"| {model} | {cells} | {invalid} |")


def print_record(set_name: str, reports: dict[str, dict], digests: dict[str, str]) -> None:
    print("\n기록할 값")
    print(f"- 실행 시각: {datetime.now():%Y-%m-%d %H:%M}")
    print(f"- 문항 세트: {set_name}")
    print(f"- 하네스: src/student_bot/__init__.py (sha256 {harness_digest()})")
    for model, report in reports.items():
        print(f"- {model}: 전체 평균 {report['mean_score']:.2f}, Ollama ID {digests[model]}")
    try:
        print(f"- Ollama 버전: {fetch('/api/version')['version']}")
    except OSError as exc:
        print(f"- Ollama 버전: 확인 못 함 ({type(exc).__name__})")


def compare(models: list[str], set_name: str) -> dict[str, dict]:
    """모델마다 같은 하네스·같은 문항 세트로 재고 실패 종류 표와 비교 표를 출력한다. 모델 이름 → 채점 결과를 돌려준다."""
    configure_utf8()
    try:
        questions, answers = load_set(set_name)
        errors, warnings = check(set_name)
    except ValueError as exc:
        raise SystemExit(f"평가 시작 오류: {exc}") from None
    print(f"문항 세트 {set_name}: {len(questions)}문항, 검사 오류 {len(errors)}건, 경고 {len(warnings)}건")
    for message in errors + warnings:
        print(" ", message)
    if errors:
        raise SystemExit("오류를 고친 뒤 다시 실행하세요. 평가는 시작하지 않았습니다.")
    registered = registered_models()
    digests = {}
    for model in models:
        if tagged(model) not in registered:
            raise SystemExit(f"Ollama에 없는 모델입니다: {model}. ollama list로 이름을 확인하세요. "
                             "wku-base는 uv run prepare가, 학습한 모델은 uv run ex02가 등록합니다.")
        digests[model] = registered[tagged(model)]
    check_harness()
    print(f"모델 준비: 워커 시작마다 최대 {WARMUP_TIMEOUT:g}초, 준비 질문은 점수에서 제외합니다.")
    print(f"평가: 문항당 최대 {QUESTION_TIMEOUT:g}초입니다.", flush=True)
    reports = {}
    try:
        for model in dict.fromkeys(models):  # 같은 이름이 두 번 있어도 한 번만 잰다.
            print(f"\n===== {model} =====", flush=True)
            reports[model] = evaluate_model(model, questions, answers, on_result=print_result)
            print_summary(reports[model])
            print_failures(reports[model])
    except KeyboardInterrupt:
        print("\n평가 중단: 워커 종료 완료. 비교 표는 출력하지 않습니다.")
        return reports
    print_comparison(set_name, reports)
    print_record(set_name, reports, digests)
    return reports
