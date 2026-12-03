"""Ollama의 도구 호출 제안을 터미널에서 읽고 WlEno에서 실행한다."""

import json

from wleno.control import Board

from shared import TOOLS, WLENO_HTTP_URL, WLENO_TCP_PORT, ask_ollama, board_calls


def main():
    print("도구:", ", ".join(tool["name"] for tool in TOOLS))
    print("제어 요청을 입력하세요. /bye 또는 Ctrl+C로 종료합니다.")
    with Board(port=WLENO_TCP_PORT, http_url=WLENO_HTTP_URL) as board:
        while True:
            try:
                question = input("요청> ").strip()
                if question == "/bye":
                    break
                if not question:
                    continue

                # 예: "0번 LED를 켜 줘" → function.name은 "turn_on", arguments는 {"index": 0}.
                message = ask_ollama(question, tools=TOOLS)
                tool_calls = message.get("tool_calls", [])
                print("tool_calls:", json.dumps(tool_calls, ensure_ascii=False))

                if tool_calls:
                    calls = board_calls(tool_calls)
                    # 전체 목록을 검증한 뒤 실행한다. turn_on(index=0)은 TCP 명령 "on 0"이 된다.
                    print("응답:", board.execute(calls))
                else:
                    print("실행할 호출이 없습니다.")
                print("LED:", board.state()["leds"])
            except (EOFError, KeyboardInterrupt):
                print("\n대화를 종료합니다.")
                break
            except Exception as error:
                print(f"오류: {error}")
                if board.closed:
                    print("연결이 닫혔습니다. 프로그램을 다시 실행하세요.")
                    break
