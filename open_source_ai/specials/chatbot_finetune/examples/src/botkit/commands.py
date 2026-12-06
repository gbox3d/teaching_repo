"""과제 틀의 명령. pyproject.toml의 [project.scripts]가 uv run <명령>을 이 함수들에 연결한다.

- prepare: 수업 전 한 번. 기본 모델·변환기 받기, 학습 전 모델(wku-base) 등록, 기준 기록 run-00
- check: 문항과 학습 설정 검사, 학습 예시 미리 보기, 마지막 run 이후 바뀐 문항과 설정. GPU와 Ollama 없이 돈다
- train: run 하나. 학습 → 등록 → valid·public 평가 → runs/ 기록 → 앞 run과 비교
- compare: 두 run의 점수와 문항별 차이. 기록 파일만 읽는다
- chat: run의 모델과 대화
- verify: 제출 전 확인. 하네스의 MODEL(내려받은 모델)로 다시 재고 run 기록과 대조한다
"""

import re
import sys

from botkit import runs, training
from botkit.data import SETS, check as check_set, counts, coverage, load_set, sft_rows
from botkit.evaluation import EVAL_SETS, load_eval_sets, measure
from botkit.harness import check_harness, harness_digest, harness_model
from botkit.ollama import fetch, model_sha256, require_ollama, tagged
from shared import configure_utf8

SHOW_WIDTH = 300  # check가 보여 주는 학습 예시의 메시지는 이 글자 수까지만 보인다.


def ollama_version() -> str:
    try:
        return fetch("/api/version")["version"]
    except OSError:
        return "확인 못 함"


def prepare() -> None:
    """수업 전에 한 번 실행한다. 끝난 단계는 건너뛰므로 중간에 끊겨도 다시 실행하면 이어진다."""
    configure_utf8()
    gguf = training.prepare_base()
    print(f"[4/4] 기준 모델 평가와 기록: {runs.BASE_RUN}", flush=True)
    if runs.BASE_RUN in runs.runs():
        print(f"  기존 기록 사용: runs/{runs.BASE_RUN}/")
    else:
        snapshot = runs.read_snapshot()
        sets = load_eval_sets()
        check_harness()
        reports = measure(training.BASE_NAME, sets, detailed=False)
        runs.record(runs.BASE_RUN, note="학습 전 기본 모델", snapshot=snapshot, reports=reports,
                    gguf=training.gguf_record(gguf), harness=harness_digest(), ollama=ollama_version())
    print(f"\n준비 완료: {training.BASE_NAME}")
    print(f"상세 결과: runs/{runs.BASE_RUN}/README.md")
    print("다음: uv run check")


def check() -> None:
    """문항 세트를 검사하고, 학습 문항이 어떤 학습 예시가 되는지 본다. data/의 문항을 고칠 때마다 먼저 실행한다."""
    configure_utf8()
    failed = False
    try:
        for name in SETS:
            questions, _ = load_set(name)
            errors, warnings = check_set(name)
            failed = failed or bool(errors)
            size = f"{len(questions)}문항"
            if not errors:  # 형식이 틀린 세트는 범주를 셀 수 없다.
                size += " (" + ", ".join(f"{category} {count}" for category, count in counts(questions).items()) + ")"
            print(f"[{name}] {size} · 오류 {len(errors)}건, 경고 {len(warnings)}건")
            for message in errors:
                print("  오류", message)
            for message in warnings:
                print("  경고", message)
        if failed:
            print("\n오류를 고친 뒤 다시 실행하세요. 오류가 남아 있으면 uv run train이 시작하지 않습니다.")
            raise SystemExit(1)
        questions, answers = load_set("train")
    except ValueError as exc:
        print(f"문항 파일 오류: {exc}")
        raise SystemExit(1) from exc
    print("\n학습 문항이 묻는 사실 수(근거 문서별):",
          ", ".join(f"{doc_id} {count}" for doc_id, count in sorted(coverage(answers).items())))
    rows, skipped = sft_rows(questions, answers)
    print(f"학습 예시 {len(rows)}건, 제외 {len(skipped)}건")
    for line in skipped:
        print("  제외", line)
    settings = training.load_settings()
    print(f"학습 설정({training.SETTINGS_FILE.name}): {training.settings_text(settings)}")
    if rows:
        print("\n첫 학습 예시: 모델이 받는 대화(system, user)와 그대로 출력하도록 배우는 답(assistant)")
        for message in rows[0]["messages"]:
            content = " ".join(message["content"].split())
            if message["role"] != "assistant" and len(content) > SHOW_WIDTH:
                content = content[:SHOW_WIDTH] + "..."
            print(f"  [{message['role']}] {content}")
    recorded = runs.runs()
    if recorded:
        print(f"\n마지막 run({recorded[-1]}) 이후 바뀐 문항")
        for name, label in runs.SNAPSHOT_SETS.items():
            print(" ", runs.change_line(label, runs.run_changes(recorded[-1], None, name)))
        line = runs.settings_line(runs.load(recorded[-1])["training"], settings)
        if line:  # run-00은 학습하지 않은 기록이라 견줄 설정이 없다.
            print(" ", line)
    run = runs.next_run()
    print(f"\n다음 run은 {run}({runs.model_name(run)})입니다. uv run train \"무엇을 바꿨는지\"로 학습합니다.")


def train() -> None:
    """run 하나를 만든다. 명령 뒤의 글은 메모로 기록된다(예: uv run train "unknown 문항 6개 더함")."""
    configure_utf8()
    note = " ".join(sys.argv[1:]).strip()
    run = runs.next_run()
    name = runs.model_name(run)
    settings = training.load_settings()  # 학습 중에 training.toml을 고쳐도 이 run에는 지금 읽은 값을 쓴다.
    training.require_ready(name)
    print(f"{run} 시작: 모델 {name}, 메모 {note or '없음'}", flush=True)
    print("[1/6] 문항 검사와 학습 예시 만들기", flush=True)
    print(f"학습 설정({training.SETTINGS_FILE.name}): {training.settings_text(settings)}")
    snapshot = runs.read_snapshot()  # 학습 중에 data/를 고쳐도 기록에는 학습에 쓴 문항이 남는다.
    rows, skipped = training.training_rows()
    sets = load_eval_sets()
    check_harness()
    stats = training.train(name, rows, settings)
    print(f"[6/6] 평가와 기록: {', '.join(EVAL_SETS)}", flush=True)
    try:
        reports = measure(name, sets, detailed=False)
    except KeyboardInterrupt:
        raise SystemExit(f"\n평가를 멈췄습니다. {run} 기록은 남기지 않았습니다. uv run train을 다시 실행하면 "
                         f"같은 {run}으로 처음부터 다시 합니다.") from None
    gguf = stats.pop("gguf")
    folder = runs.record(run, note=note, snapshot=snapshot, reports=reports, gguf=gguf,
                         harness=harness_digest(), ollama=ollama_version(), training={**stats, "skipped": skipped})
    before = runs.previous(run)
    previous = runs.load(before)["sets"] if before else {}
    print(f"\n학습 완료: {run} ({name})")
    for set_name, report in reports.items():
        prior = previous.get(set_name)
        change = ""
        if prior:
            if runs.signature(prior) == runs.signature(report):
                change = f" ({before} 대비 {report['mean_score'] - prior['mean_score']:+.2f})"
            else:
                change = " (평가 문항 변경)"
        print(f"  {set_name}: {report['mean_score']:.2f}/100{change}")
    print(f"상세 결과: runs/{folder.name}/README.md")
    if before:
        print(f"자세한 비교: uv run compare {runs.run_number(before)} {runs.run_number(run)}")
    print(f"대화: uv run chat {runs.run_number(run)}")


def compare() -> None:
    """두 run을 비교한다. uv run compare는 마지막 두 run, uv run compare 3은 run-03과 그 앞 run,
    uv run compare 1 3은 run-01과 run-03을 견준다."""
    configure_utf8()
    args = sys.argv[1:]
    if len(args) > 2:
        raise SystemExit("사용법: uv run compare [run] [run]  (예: uv run compare 1 3)")
    if not args:
        recorded = runs.runs()
        if len(recorded) < 2:
            raise SystemExit(f"비교할 run이 둘 이상 있어야 합니다. 있는 run: {', '.join(recorded) or '없음'}")
        old, new = recorded[-2:]
    elif len(args) == 1:
        new = runs.resolve(args[0])
        old = runs.previous(new)
        if old is None:
            raise SystemExit(f"{new}보다 앞선 run이 없습니다.")
    else:
        old, new = (runs.resolve(arg) for arg in args)
    runs.print_comparison(old, new)


def chat() -> None:
    """run의 모델과 대화한다. uv run chat은 마지막 run, uv run chat 2는 run-02의 모델이다.
    run 번호 대신 Ollama 모델 이름을 줘도 된다(예: uv run chat hf.co/<사용자>/<저장소>)."""
    configure_utf8()
    args = sys.argv[1:]
    if len(args) > 1:
        raise SystemExit("사용법: uv run chat [run 번호 또는 Ollama 모델 이름]")
    if args and not re.fullmatch(r"(?:run-)?\d+", args[0]):
        name = label = args[0]
    else:
        recorded = runs.runs()
        if not recorded:
            raise SystemExit("run 기록이 없습니다. 먼저 uv run prepare를 실행하세요.")
        run = runs.resolve(args[0]) if args else recorded[-1]
        name = runs.model_name(run)
        label = f"{name} ({run})"
    if tagged(name) not in require_ollama():
        raise SystemExit(f"Ollama에 {name} 모델이 없습니다. ollama list로 확인하세요. 지운 run이면 다른 run을 고릅니다.")
    import student_bot
    from shared import chat as start_chat

    student_bot.MODEL = name  # answer()는 부를 때마다 이 전역 값을 읽는다.
    print(f"대화 모델: {label}")
    start_chat()


def verify() -> None:
    """제출 전 확인. 하네스의 MODEL(교수자가 내려받을 이름)로 받은 모델을 valid·public으로 다시 재고 run 기록과 대조한다."""
    configure_utf8()
    name = harness_model()
    registered = require_ollama()
    print(f"하네스의 MODEL: {name}")
    if "/" not in name:
        print("주의: 이 PC에만 있는 이름입니다. 제출할 때는 교수자가 내려받을 이름"
              "(hf.co/<사용자>/<저장소> 또는 <사용자>/<모델>)으로 바꾸고, ollama pull로 받은 뒤 다시 확인합니다.")
    if tagged(name) not in registered:
        raise SystemExit(f"Ollama에 {name} 모델이 없습니다. ollama pull {name}으로 받은 뒤 다시 실행하세요.")
    digest = model_sha256(name)
    recorded_runs = runs.runs()
    matched = [run for run in recorded_runs if runs.load(run)["gguf"]["sha256"] == digest]
    print(f"GGUF sha256: {digest or '읽지 못함'}")
    if matched:
        print(f"run 기록과 대조: {', '.join(matched)}의 GGUF와 같습니다.")
    elif not recorded_runs:
        print("run 기록과 대조: 이 폴더에 run 기록(runs/)이 없어 건너뜁니다.")
    else:
        print("경고: 어느 run의 GGUF와도 같지 않습니다. 올린 파일이 고른 run의 outputs/wku-run-NN/wku-run-NN.gguf인지 확인하세요.")
    sets = load_eval_sets()
    check_harness()
    reports = measure(name, sets)
    recorded = runs.load(matched[-1]) if matched else None
    title = f"{matched[-1]} 기록" if matched else "run 기록"
    print(f"\n| 세트 | 지금 잰 점수 | {title} | 차이 |")
    print("|---|---:|---:|---:|")
    for set_name, report in reports.items():
        before = recorded["sets"].get(set_name) if recorded else None
        if before and runs.signature(before) != runs.signature(report):
            before = None  # 그 run 뒤에 문항이 바뀌었으면 점수를 견주지 않는다.
        old = before["mean_score"] if before else None
        change = "-" if old is None else f"{report['mean_score'] - old:+.2f}"
        print(f"| {set_name} | {report['mean_score']:.2f} | {runs.number(old)} | {change} |")
    print("\n제출할 값")
    print(f"- 내려받을 이름: {name}")
    print(f"- GGUF sha256: {digest}")
    print(f"- run: {', '.join(matched) or '대조되지 않음'}")
    print("- GitHub: MODEL 줄을 바꾼 이 상태로 commit·push하고 그 commit ID(git rev-parse HEAD)를 적습니다.")
