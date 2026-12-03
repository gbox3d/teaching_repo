from wleno.control import http_json
from wleno.control.models import TOOLS

MODEL = "qwen3.5:2b"
OLLAMA_URL = "http://127.0.0.1:11434/api/chat"
# ex01~ex03이 접속하는 WlEno 시뮬레이터. 시뮬레이터를 다른 포트로 켰다면 이 두 값을 바꾼다.
WLENO_TCP_PORT = 8266  # 명령 전송
WLENO_HTTP_URL = "http://127.0.0.1:8080"  # GET /state로 상태 확인
SYSTEM_PROMPT = (
    "Use only the provided LED tools. LED indices are 0 to 3 and brightness is 0 to 255. "
    "Never guess missing indices or values. Unsupported, ambiguous, or invalid requests "
    "require no tool call. Never substitute a supported read for a requested write. "
    "Setting or changing temperature or humidity is unsupported and requires no tool call. "
    "Each request is independent."
)


def ask_ollama(question, *, tools):
    """현재 문장과 도구의 이름·설명·인자 명세를 POST /api/chat으로 보낸다."""
    request = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": question},
        ],
        "tools": [{"type": "function", "function": tool} for tool in tools],
        "stream": False,
        "think": False,
        "options": {"temperature": 0, "num_predict": 256},
    }
    response = http_json(OLLAMA_URL, request, timeout=120)
    return response["message"]


def board_calls(tool_calls):
    """Ollama가 제안한 각 함수에서 Board가 받을 이름과 인자를 꺼낸다."""
    calls = []
    for item in tool_calls:
        function = item["function"]
        calls.append({"name": function["name"], "arguments": function["arguments"]})
    return calls


def predict(question):
    """ex03은 ex02와 같은 요청으로 얻은 호출 목록을 정답과 비교한다."""
    message = ask_ollama(question, tools=TOOLS)
    return board_calls(message.get("tool_calls", []))
