"""하네스에 Ollama 모델을 끼워 14주차 채점기로 재고, 잃은 점수를 실패 종류별로 나눈다.
채점은 shared.evaluation.evaluate가 그대로 한다. 이 모듈은 모델 바꿔 끼우기와 결과 읽기를 더한다."""

import json
import sys

from botkit.data import check, load_set
from botkit.ollama import loaded_models, tagged, unload_models
from shared.evaluation import QUESTION_TIMEOUT, WARMUP_TIMEOUT, evaluate

RESPONSE_WIDTH = 160  # 터미널에서 문항별 응답·오류와 실패한 문항의 질문은 이 글자 수까지만 보여 준다.
EVAL_SETS = ("valid", "public")  # run마다 재는 문항 세트. valid는 data/의 검증 문항, public은 14주차 공개 20문항

# 실패 종류. 표는 이 순서로 출력한다.
STATUS_KINDS = {"timeout": "시간 초과", "error": "실행 오류", "invalid_response": "형식 오류"}
KINDS = (*STATUS_KINDS.values(), "답변 불가인데 답함", "답할 수 있는데 거절",
         "사실 누락·불필요한 답", "출처 누락·불필요한 출처")


def load_eval_sets() -> dict[str, tuple[list, list]]:
    """잴 문항 세트를 읽고 검사한다. 오류가 있으면 학습·평가를 시작하기 전에 멈춘다."""
    sets = {}
    for name in EVAL_SETS:
        try:
            errors, warnings = check(name)
            sets[name] = load_set(name)
        except ValueError as exc:
            raise SystemExit(f"{name} 문항 오류: {exc}") from None
        for message in errors + warnings:
            print(" ", message)
        if errors:
            raise SystemExit(f"{name} 문항의 오류를 고친 뒤 다시 실행하세요. uv run check로 먼저 확인할 수 있습니다.")
    return sets


def evaluate_model(model: str, questions: list, answers: list, on_result=None) -> dict:
    """하네스(student_bot)의 MODEL을 model로 바꿔 문항 세트를 잰다.
    같은 형식의 다른 문항(예: 강의자의 비공개 문항)도 이 함수에 그대로 넣어 잰다.
    이 프로세스는 하네스를 import하지 않는다. 하네스는 워커 프로세스 안에서만 실행된다."""
    try:
        unload_models()  # 모델을 새로 올린 상태에서 재야 실행마다 조건이 같다.
    except OSError:
        pass  # Ollama에 연결하지 못하면 문항마다 실행 오류로 기록된다.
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


def measure(model: str, sets: dict[str, tuple[list, list]], *, detailed: bool = True) -> dict[str, dict]:
    """세트 이름 → 채점 결과를 돌려준다. prepare·train에서는 진행과 요약만 표시한다."""
    if detailed:
        print(f"모델 준비: 워커 시작마다 최대 {WARMUP_TIMEOUT:g}초, 준비 질문은 점수에서 제외합니다. "
              f"평가: 문항당 최대 {QUESTION_TIMEOUT:g}초입니다.", flush=True)
    reports = {}
    for name, (questions, answers) in sets.items():
        if detailed:
            print(f"\n===== {model} · {name} {len(questions)}문항 =====", flush=True)
        else:
            print(f"  {name} {len(questions)}문항 평가 중 ", end="", flush=True)
        on_result = print_result if detailed else lambda _row: print(".", end="", flush=True)
        reports[name] = evaluate_model(model, questions, answers, on_result=on_result)
        if detailed:
            print_summary(reports[name])
            print_failures(reports[name])
        else:
            errors = sum(row["status"] != "ok" for row in reports[name]["results"])
            print(f" 완료 (평균 {reports[name]['mean_score']:.2f}/100, 오류 {errors}건)", flush=True)
    return reports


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


def failure_lines(report: dict) -> list[str]:
    """실패 종류 표의 마크다운 줄. 터미널과 run 기록의 README.md가 같은 표를 쓴다."""
    total = report["total"]
    lines = ["| 종류 | 문항 수 | 문항 id | 잃은 점수 합 | 전체 평균에서 빠진 점수 |", "|---|---:|---|---:|---:|"]
    for kind, ids, lost in failure_table(report["results"]):
        lines.append(f"| {kind} | {len(ids)} | {', '.join(ids) or '-'} | {lost:.2f} | {lost / total:.2f} |")
    return lines


def expected_text(gold: dict) -> str:
    """정답을 응답과 같은 모양으로 줄여 쓴다. 사실마다 첫 번째 허용 표현만 보인다."""
    if gold["abstain"]:
        return "답변 불가"
    return json.dumps({"answers": [group[0] for group in gold["expected"]], "sources": gold["sources"]},
                      ensure_ascii=False)


def response_text(row: dict) -> str:
    return json.dumps(row["response"], ensure_ascii=False)


def shorten(text: str) -> str:
    text = " ".join(text.split())
    return text if len(text) <= RESPONSE_WIDTH else text[:RESPONSE_WIDTH] + "..."


def print_result(row: dict) -> None:
    lost = lost_points(row)
    failures = ", ".join(f"{kind} -{points:.2f}" for kind, points in lost.items())
    print(f"[{row['id']}] {row['category']}  점수 {row['score']:.2f}  status={row['status']}"
          f"  실패: {failures or '없음'}")
    if lost:  # 실패한 문항은 질문과 정답도 보여 준다. 같은 질문을 uv run chat에 넣어 다시 볼 때 쓴다.
        print("    질문", shorten(row["question"]))
        print("    정답", shorten(expected_text(row["gold"])))
    print("    응답", shorten(response_text(row)), flush=True)
    if row["error"]:
        print("    오류", shorten(row["error"]), flush=True)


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
    for line in failure_lines(report):
        print(line)
    missing = sum(lost for _, _, lost in failure_table(report["results"])) / total
    mean = report["mean_score"]
    print(f"빠진 점수 합 {missing:.2f} + 전체 평균 {mean:.2f} = {missing + mean:.2f}")
