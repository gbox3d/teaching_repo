"""녹화 제안으로 13주 평가를 다시 돌리고 문항마다 판정을 붙인다. 이 파일은 고치지 않는다.

data/predictions.json 은 평가 16문항의 녹화 제안(질문 → 호출 목록)이다. 실제 모델 출력이 아니다.
시뮬레이터에 연결해 온습도를 맞추고 wleno 의 evaluate 를 그대로 돌린 뒤,
문항마다 classify 판정, 판정별 개수, 평가 요약, 센서 반환을 출력한다.
"""

import contextlib
import copy
import io
import json
from collections import Counter
from pathlib import Path

from wleno.control import Board, http_json, load_cases
from wleno.control.evaluation import evaluate

from .classify import classify

DATA_FILE = Path(__file__).resolve().parents[2] / "data" / "predictions.json"
# 시뮬레이터를 다른 포트로 켰다면 이 두 값을 바꾼다(10주 shared 와 같은 이름).
WLENO_TCP_PORT = 8266  # 명령 전송
WLENO_HTTP_URL = "http://127.0.0.1:8080"  # GET /state, POST /set
TEMPERATURE = 26.0
HUMIDITY = 55.0
SUMMARY_KEYS = ("function_accuracy", "call_accuracy", "success_rate", "false_call_rate")


def short(calls):
    """호출 목록을 turn_on(1) 꼴의 한 줄로 쓴다. 인수는 JSON 표기 그대로 보인다."""
    if not calls:
        return "[]"
    parts = []
    for call in calls:
        args = ", ".join(json.dumps(value, ensure_ascii=False) for value in call.get("arguments", {}).values())
        parts.append(f"{call.get('name')}({args})")
    return "[" + ", ".join(parts) + "]"


def recorded(predictions):
    """질문을 받아 녹화한 호출 목록의 사본을 돌려주는 predict. 녹화에 없는 질문은 빈 목록이다."""
    def predict(question):
        return copy.deepcopy(predictions.get(question, []))
    return predict


def main():
    predictions = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    cases = load_cases()
    try:
        board = Board(port=WLENO_TCP_PORT, http_url=WLENO_HTTP_URL)
    except (OSError, ValueError) as error:
        print("연결 오류:", error)
        print("다른 터미널에서 uv run wleno --bind 127.0.0.1 로 시뮬레이터를 켠 뒤 다시 실행한다.")
        raise SystemExit(1)
    with board:
        http_json(WLENO_HTTP_URL + "/set", {"temperature": TEMPERATURE, "humidity": HUMIDITY}, timeout=5)
        log = io.StringIO()
        with contextlib.redirect_stdout(log):  # evaluate 의 문항별 출력(응답 시간 포함)은 보이지 않는다
            rows, summary = evaluate(recorded(predictions), board, cases)
        sensor = board.execute([{"name": "read_environment", "arguments": {}}])[0]["value"]
    print(f"녹화 제안 {len(cases)}문항을 시뮬레이터에서 평가했다. 온도 {TEMPERATURE}, 습도 {HUMIDITY}")
    verdicts = []
    for case, row in zip(cases, rows):
        verdict = classify(copy.deepcopy(case["calls"]), copy.deepcopy(predictions.get(case["query"], [])))
        verdicts.append(verdict)
        print(f"{case['id']} 기대={short(case['calls'])} 제안={short(row['calls'])} "
              f"완전일치={row['exact']} 성공={row['success']} 판정={verdict}")
    counts = Counter(str(verdict) for verdict in verdicts)
    print("판정별 개수: " + ", ".join(f"{name}={counts[name]}" for name in sorted(counts)))
    values = [f"{key}={summary[key] if summary[key] is None else round(summary[key], 4)}" for key in SUMMARY_KEYS]
    print("평가 요약: " + ", ".join(values) + f", error_count={summary['error_count']}")
    print("센서 반환:", sensor)
