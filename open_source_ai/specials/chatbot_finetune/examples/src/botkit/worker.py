"""채점기가 띄우는 워커. 하네스(student_bot)의 MODEL을 첫 인수로 바꾼 뒤 14주차 워커를 그대로 실행한다.
통신 규칙(질문 문자열만 받는 JSON Lines)은 shared.worker의 것이며 여기서 다시 쓰지 않는다."""

import sys


def main() -> None:
    if len(sys.argv) != 2 or not sys.argv[1].strip():
        raise SystemExit("사용법: python -m botkit.worker <Ollama 모델 이름>")
    protocol_output = sys.stdout
    # 하네스를 import할 때 나오는 출력이 채점기와 주고받는 줄에 섞이지 않게 한다.
    sys.stdout = sys.stderr
    import student_bot

    student_bot.MODEL = sys.argv[1]  # answer()는 호출할 때마다 이 전역 값을 읽는다.
    sys.stdout = protocol_output
    from shared.worker import main as serve

    serve()


if __name__ == "__main__":
    main()
