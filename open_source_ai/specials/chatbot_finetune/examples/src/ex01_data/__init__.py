"""문항 세트를 검사하고, 학습 문항이 어떤 학습 예시가 되는지 본다. GPU와 Ollama가 필요 없다.
data/의 문항을 고칠 때마다 이 명령으로 먼저 확인한다."""

from botkit.data import SETS, check, counts, coverage, load_set, sft_rows
from shared import configure_utf8

SHOW_WIDTH = 300  # 학습 예시의 메시지는 이 글자 수까지만 보여 준다.


def main() -> None:
    configure_utf8()
    failed = False
    try:
        for name in SETS:
            questions, _ = load_set(name)
            errors, warnings = check(name)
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
            print("\n오류를 고친 뒤 다시 실행하세요. train의 오류는 ex02를, 평가할 세트의 오류는 ex03을 멈춥니다.")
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
    if rows:
        print("\n첫 학습 예시: 모델이 받는 대화(system, user)와 그대로 출력하도록 배우는 답(assistant)")
        for message in rows[0]["messages"]:
            content = " ".join(message["content"].split())
            if message["role"] != "assistant" and len(content) > SHOW_WIDTH:
                content = content[:SHOW_WIDTH] + "..."
            print(f"  [{message['role']}] {content}")
        print("\n학습 예시 전체는 ex02가 outputs/<MODEL 이름>/train.jsonl에 저장합니다.")
