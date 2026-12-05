"""응답 넷을 14주 공개 평가 산식으로 채점해 목표 점수와 견준다. 이 파일은 고치지 않는다.

data/targets.json 의 문항 id·목표 점수와 data/responses.json 의 응답을 번호 순서로 짝짓고,
14주 shared.evaluation.score_response 와 공개 정답(public_answers.json)으로 채점한다.
"""

import json
from pathlib import Path

from shared import DATA_DIR, configure_utf8
from shared.evaluation import score_response

ROOT = Path(__file__).resolve().parents[2]
TARGETS_FILE = ROOT / "data" / "targets.json"
RESPONSES_FILE = ROOT / "data" / "responses.json"


def read_json(path):
    try:
        return json.loads(path.read_text(encoding="utf-8-sig"))
    except json.JSONDecodeError as error:
        print(f"{path.parent.name}/{path.name}을 JSON으로 읽을 수 없다: {error.lineno}행 {error.colno}열 {error.msg}")
        raise SystemExit(1)


def main():
    configure_utf8()
    golds = {gold["id"]: gold for gold in read_json(DATA_DIR / "public_answers.json")}
    questions = {item["id"]: item["question"] for item in read_json(DATA_DIR / "public_questions.json")}
    targets = read_json(TARGETS_FILE)
    responses = read_json(RESPONSES_FILE)
    if not isinstance(responses, list) or len(responses) != len(targets):
        print(f"data/responses.json은 응답 {len(targets)}개의 목록이어야 한다. 번호와 id는 그대로 둔다.")
        raise SystemExit(1)
    same = 0
    for target, row in zip(targets, responses):
        number, qid = target["no"], target["id"]
        print(f"\n응답 {number} [{qid}] {questions[qid]}")
        if not isinstance(row, dict) or row.get("no") != number or row.get("id") != qid:
            print(f"  응답 {number}의 번호나 id가 바뀌었다. data/responses.json의 no·id는 배부본 그대로 둔다 → 다름")
            continue
        result = score_response(row.get("response"), golds[qid])
        sub = result["subscores"]
        hit = result["status"] == "ok" and f"{result['score']:.2f}" == f"{target['target']:.2f}"
        same += hit
        print(f"  score={result['score']:.2f} 목표={target['target']:.2f} status={result['status']} "
              f"answer_f1={sub['answer_f1']:.4f} source_f1={sub['source_f1']:.4f} → {'맞음' if hit else '다름'}")
        if result["error"]:
            print("  error:", result["error"])
    print(f"\n목표와 같은 응답: {same}/{len(targets)}")
