"""학습 데이터 배부본 검사. 이 파일은 고치지 않는다.

data/train_examples.jsonl 을 행마다 읽어 12주 함수 계약(wleno 호출 검사)으로 보고,
12주 read_training 과 평가 문항 중복 검사를 거친 뒤 고칠 행의 호출과 기대 LED를 출력한다.
"""

import json
from pathlib import Path

from wleno.control import load_cases, validate_calls
from wleno.control.evaluation import INITIAL_LEDS, expected_leds
from wleno.control.training import read_training

DATA_FILE = Path(__file__).resolve().parents[2] / "data" / "train_examples.jsonl"
CHECK_LINES = [11, 23, 26, 43]  # 문제지 값 표의 고칠 행(1부터 센 행 번호)
ROW_COUNT = 48


def short(calls):
    """호출 목록을 turn_on(index=1) 꼴의 한 줄로 쓴다."""
    if not calls:
        return "호출 없음"
    parts = []
    for call in calls:
        args = ", ".join(f"{key}={json.dumps(value, ensure_ascii=False)}" for key, value in call["arguments"].items())
        parts.append(f"{call['name']}({args})")
    return ", ".join(parts)


def check_rows(text):
    """행마다 JSON·query·answers 를 본다. (읽은 행 목록, [(행 번호, 까닭)])을 돌려준다."""
    rows, problems, seen = [], [], {}
    lines = text.splitlines()
    for number, line in enumerate(lines, 1):
        if not line.strip():
            problems.append((number, "빈 줄이다. 한 행은 한 줄이고 행 사이에 빈 줄을 두지 않는다"))
            continue
        try:
            row = json.loads(line)
        except json.JSONDecodeError as error:
            problems.append((number, f"JSON으로 읽을 수 없다({error.msg}, {error.colno}열)"))
            continue
        if not isinstance(row, dict) or not isinstance(row.get("query"), str) or not row["query"].strip():
            problems.append((number, "query가 없거나 비어 있다"))
            continue
        if row["query"] in seen:
            problems.append((number, f"{seen[row['query']]}행과 query가 같다"))
        seen.setdefault(row["query"], number)
        try:
            validate_calls(row.get("answers"))
        except ValueError as error:
            problems.append((number, f"answers 검사 실패: {error}"))
        rows.append(row)
    if len(lines) != ROW_COUNT:
        problems.append((len(lines), f"행 수가 {len(lines)}이다. 배부본은 {ROW_COUNT}행이다(행을 더하거나 지우거나 나누지 않는다)"))
    return rows, problems


def main():
    data = DATA_FILE.read_bytes()
    if data.startswith(b"\xef\xbb\xbf"):
        print("data/train_examples.jsonl 첫 줄 앞에 BOM이 있다. VS Code 오른쪽 아래의 인코딩을 눌러 UTF-8로 다시 저장한다.")
        raise SystemExit(1)
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        print("data/train_examples.jsonl이 UTF-8이 아니다. VS Code에서 UTF-8로 다시 저장한다.")
        raise SystemExit(1)
    rows, problems = check_rows(text)
    if problems:
        print("검사 실패:")
        for number, reason in problems:
            print(f"  {number}행: {reason}")
        raise SystemExit(1)
    read_training(DATA_FILE)  # 12주 학습 함수가 쓰는 같은 검사
    overlap = sorted({row["query"] for row in rows} & {case["query"] for case in load_cases()})
    if overlap:
        print("검사 실패: 평가 문항과 같은 query가 있다:", overlap)
        raise SystemExit(1)
    no_calls = sum(not row["answers"] for row in rows)
    print(f"검사 통과: 학습 {len(rows)}개, 무호출 {no_calls}개")
    print(f"고칠 행의 호출과 기대 LED(초기 {INITIAL_LEDS}):")
    for number in CHECK_LINES:
        row = rows[number - 1]
        print(f"{number}행 {row['query']} → {short(row['answers'])} → LED {expected_leds(row['answers'])}")
