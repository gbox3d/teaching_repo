"""REST Client 요청 한 건에서 Ollama 도구 제안, WlEno 실행, 상태 확인까지 처리한다."""

import json
from http.client import HTTPException
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlsplit

from wleno.control import http_json

from shared import OLLAMA_URL, TOOLS, board_calls
from . import simulator_port
from .wleno_http import execute_tools, read_state


def offered_tools(payload):
    if not isinstance(payload, dict) or not isinstance(payload.get("model"), str) or not payload["model"]:
        raise ValueError("model에 Ollama 모델 이름을 지정하세요.")
    if not isinstance(payload.get("messages"), list) or not payload["messages"]:
        raise ValueError("messages에 요청 문장을 넣으세요.")
    if payload.get("stream") is not False:
        raise ValueError("실행기는 stream: false로 완성된 도구 호출 목록을 받습니다.")
    if not isinstance(payload.get("tools"), list) or not payload["tools"]:
        raise ValueError("tools에 사용할 WlEno 함수 명세를 넣으세요.")
    allowed = {tool["name"] for tool in TOOLS}
    names = set()
    for tool in payload["tools"]:
        if not isinstance(tool, dict) or tool.get("type") != "function" or not isinstance(tool.get("function"), dict):
            raise ValueError("tools에는 function 형식의 도구 명세가 필요합니다.")
        name = tool["function"].get("name")
        if not isinstance(name, str) or name not in allowed:
            raise ValueError("등록된 WlEno 도구만 사용할 수 있습니다.")
        names.add(name)
    return names


def run_chat(payload, names, port):
    response = http_json(OLLAMA_URL, payload, timeout=120)
    try:
        tool_calls = response["message"].get("tool_calls", [])
        if not isinstance(tool_calls, list):
            raise TypeError
        calls = board_calls(tool_calls)
    except (AttributeError, KeyError, TypeError) as error:
        raise ValueError("Ollama의 message.tool_calls 형식을 확인하세요.") from error
    if any(not isinstance(call["name"], str) or call["name"] not in names for call in calls):
        raise ValueError("Ollama가 이 요청의 tools에 없는 함수를 제안했습니다.")
    results = execute_tools(calls, port)
    state = read_state(port)
    if not isinstance(state, dict) or not isinstance(state.get("leds"), list):
        raise ValueError(f"WlEno HTTP {port}의 /state에서 LED 상태를 읽을 수 없습니다.")
    return {"tool_calls": tool_calls, "results": results, "state": state}


class ChatHandler(BaseHTTPRequestHandler):
    def reply(self, status, data):
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        if self.path != "/api/chat":
            return self.reply(404, {"error": "POST /api/chat을 사용하세요."})
        if self.headers.get_content_type() != "application/json":
            return self.reply(415, {"error": "Content-Type은 application/json이어야 합니다."})
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if size > 64 * 1024:
                return self.reply(413, {"error": "요청 본문은 최대 64 KiB입니다."})
            if size <= 0:
                raise ValueError("JSON 본문이 필요합니다.")
            payload = json.loads(self.rfile.read(size))
            names = offered_tools(payload)
        except ValueError as error:
            return self.reply(400, {"error": str(error)})
        try:
            port = simulator_port()
            if port == self.server.server_port:
                raise ValueError(".env의 WLENO_HTTP_PORT를 WlEno 시뮬레이터 포트로 지정하세요.")
        except (ValueError, OSError) as error:
            return self.reply(503, {"error": str(error)})
        try:
            result = run_chat(payload, names, port)
        except ValueError as error:
            return self.reply(422, {"error": str(error)})
        except (OSError, HTTPException) as error:
            return self.reply(502, {"error": f"Ollama 또는 WlEno 연결 오류: {error}"})
        except (KeyError, TypeError, AttributeError) as error:
            return self.reply(502, {"error": f"WlEno 응답 형식 오류: {error}"})
        self.reply(200, result)

    def do_GET(self):
        self.reply(405 if self.path == "/api/chat" else 404, {"error": "POST /api/chat을 사용하세요."})


def serve(port):
    if port == urlsplit(OLLAMA_URL).port:
        raise ValueError(f"{port}는 Ollama의 모델 요청 포트입니다. 실행기의 --port에는 다른 번호를 지정하세요.")
    with HTTPServer(("127.0.0.1", port), ChatHandler) as server:
        print(f"실행기: http://127.0.0.1:{port}/api/chat (종료: Ctrl+C)", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
