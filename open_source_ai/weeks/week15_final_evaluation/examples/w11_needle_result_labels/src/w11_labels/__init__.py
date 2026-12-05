"""Needle 반환 판정 연습. 레코드의 형식은 Needle 반환 형식을 따르고 값은 수업용이다."""

import json
import unicodedata
from collections import Counter
from pathlib import Path

RECORDS = Path(__file__).resolve().parents[2] / "data" / "records.json"
CORRECT = "정답"


def classify(expected, result):
    """기대 호출과 Needle 반환 하나를 받아 판정 글자 하나를 돌려준다.

    expected: 기대 호출 목록. [{"name": ..., "arguments": {...}}, ...], 무호출 문항은 []
    result: Needle 반환 dict. 키는 success, function_calls, confidence, error, validation({"ungrounded": [...]})
    돌려줄 판정 글자와 판정 순서는 문제의 값 표를 따른다.
    """
    return None


def pad(text, width):
    """터미널에서 한글이 두 칸을 차지하는 것을 셈해 오른쪽을 공백으로 채운다."""
    used = sum(2 if unicodedata.east_asian_width(ch) in "WF" else 1 for ch in text)
    return text + " " * max(width - used, 0)


def average(values):
    return f"{sum(values) / len(values):.2f}" if values else "없음"


def main():
    records = json.loads(RECORDS.read_text(encoding="utf-8"))
    labels = []
    print("id   " + pad("판정", 13) + "confidence  질문")
    for record in records:
        label = classify(record["expected"], record["result"])
        labels.append(label)
        confidence = record["result"].get("confidence")
        shown = "-" if confidence is None else f"{confidence:.2f}"
        print(f"{record['id']}  {pad(str(label), 13)}{shown:>10}  {record['question']}")

    counts = Counter(str(label) for label in labels)
    print()
    print("판정별 개수: " + " · ".join(f"{name} {count}" for name, count in counts.items()))

    correct, others = [], []
    for record, label in zip(records, labels):
        confidence = record["result"].get("confidence")
        if confidence is not None:
            (correct if label == CORRECT else others).append(confidence)
    print(f"평균 confidence: {CORRECT} {average(correct)}({len(correct)}건) · "
          f"{CORRECT} 아님 {average(others)}({len(others)}건), confidence가 없는 반환은 뺐다")
