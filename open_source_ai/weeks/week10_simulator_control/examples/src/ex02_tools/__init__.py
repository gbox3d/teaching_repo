"""Ollama의 도구 호출 제안을 사용자가 지정한 WlEno HTTP 포트에서 실행한다."""

import argparse
import json
from pathlib import Path

from dotenv import dotenv_values

from shared import SYSTEM_PROMPT, ask_ollama, board_calls

from .wleno_http import execute_tools, read_state, tools_for_port

ENV_FILE = Path(__file__).with_name(".env")


def simulator_port():
    if not ENV_FILE.is_file():
        raise ValueError("src/ex02_tools/.env.sample을 같은 폴더의 .env로 복사하고 포트를 설정하세요.")
    value = dotenv_values(ENV_FILE, encoding="utf-8-sig", interpolate=False).get("WLENO_HTTP_PORT") or ""
    if not value.isascii() or not value.isdecimal() or len(value) > 5 or not 1 <= int(value) <= 65535:
        raise ValueError(".env의 WLENO_HTTP_PORT에 1~65535 범위의 정수를 지정하세요.")
    return int(value)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Ollama의 도구 호출을 WlEno에서 실행합니다.")
    parser.add_argument("--serve", action="store_true", help="REST Client용 실행기를 시작합니다.")
    parser.add_argument("--port", type=int, metavar="PORT", help="실행기의 HTTP 포트 (기본 8765)")
    args = parser.parse_args(argv)
    if args.serve:
        from .server import serve

        listen_port = 8765 if args.port is None else args.port
        if not 1 <= listen_port <= 65535:
            parser.error("--port에는 1~65535 범위의 정수를 지정하세요.")
        try:
            serve(listen_port)
        except (ValueError, OSError) as error:
            raise SystemExit(f"실행기 시작 실패: {error}") from error
        return
    if args.port is not None:
        parser.error("--port는 --serve와 함께 사용하세요.")
    try:
        port = simulator_port()
    except (OSError, ValueError) as error:
        raise SystemExit(str(error)) from error
    system_prompt = SYSTEM_PROMPT + f" The local WlEno HTTP port is {port}. Include this integer port in every tool call."
    tools = tools_for_port(port)
    print(f"WlEno: http://127.0.0.1:{port}")
    print("요청 예: 0번 LED를 켜 줘. 종료: /bye 또는 Ctrl+C")
    while True:
        try:
            question = input("요청> ").strip()
            if question == "/bye":
                break
            if not question:
                continue

            message = ask_ollama(question, tools=tools, system_prompt=system_prompt)
            tool_calls = message.get("tool_calls", [])
            print("tool_calls:", json.dumps(tool_calls, ensure_ascii=False))
            if tool_calls:
                replies = execute_tools(board_calls(tool_calls), port)
                print("응답:", replies)
            else:
                print("실행할 호출이 없습니다.")
            print(f"LED (HTTP {port}):", read_state(port)["leds"])
        except (EOFError, KeyboardInterrupt):
            print("\n대화를 종료합니다.")
            break
        except Exception as error:
            print(f"오류: {error}")
