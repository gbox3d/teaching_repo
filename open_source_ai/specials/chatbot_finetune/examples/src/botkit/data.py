"""문항 세트를 읽고, 검사하고, 학습 예시로 바꾼다. GPU와 Ollama가 필요 없다."""

import difflib
import json
import unicodedata
from pathlib import Path

import shared
from shared import normalize
from shared.evaluation import validate_dataset

ROOT = Path(__file__).resolve().parents[2]  # pyproject.toml이 있는 examples/
DATA_DIR = ROOT / "data"
# 문항 세트 이름: (질문 파일, 정답 파일). public은 14주차 공개 20문항의 사본이며 shared/data에 있다.
SETS = {
    "train": ("train_questions.json", "train_answers.json"),
    "valid": ("valid_questions.json", "valid_answers.json"),
    "public": ("public_questions.json", "public_answers.json"),
}
# 세트마다 질문이 겹치면 안 되는 평가 세트. 학습한 질문으로 다시 재면 점수가 부풀어 개선 여부를 알 수 없다.
HELD_OUT = {"train": ("valid", "public"), "valid": ("public",), "public": ()}
SIMILARITY_LIMIT = 0.85  # 평가 문항과 문장 유사도가 이 값 이상이면 낱말 몇 개만 바꾼 질문으로 보고 경고한다.


def read_json(path: Path) -> list:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise ValueError(f"문항 파일이 없습니다: {path}") from None
    except ValueError as exc:  # JSON 문법 오류, BOM, UTF-8이 아닌 인코딩이 모두 ValueError다.
        raise ValueError(f"{path.name} 파일을 JSON으로 읽지 못했습니다. 쉼표·따옴표와 "
                         f"저장 인코딩(BOM 없는 UTF-8)을 확인하세요. {exc}") from exc


def load_set(name: str) -> tuple[list, list]:
    """문항 세트의 (질문 목록, 정답 목록)을 읽는다."""
    if name not in SETS:
        raise ValueError(f"문항 세트 이름은 {', '.join(SETS)} 중 하나여야 합니다: {name!r}")
    folder = shared.DATA_DIR if name == "public" else DATA_DIR
    questions_file, answers_file = SETS[name]
    return read_json(folder / questions_file), read_json(folder / answers_file)


def squeeze(text: str) -> str:
    """채점처럼 NFKC·casefold를 적용하고 공백을 모두 지운다. 별칭이 문서 본문에 나오는지 볼 때 쓴다."""
    return "".join(unicodedata.normalize("NFKC", text).casefold().split())


def unpaired(questions: object, answers: object) -> str:
    """질문과 정답 가운데 짝이 없는 id를 적는다. 짝이 모두 맞으면 빈 문자열이다."""
    try:
        question_ids = {str(item["id"]) for item in questions}
        answer_ids = {str(item["id"]) for item in answers}
    except (TypeError, KeyError):
        return ""
    notes = [f"{label}: {', '.join(sorted(ids))}."
             for label, ids in (("정답이 없는 질문 id", question_ids - answer_ids),
                                ("질문이 없는 정답 id", answer_ids - question_ids)) if ids]
    return " ".join(notes)


def check(name: str) -> tuple[list[str], list[str]]:
    """세트 하나의 (오류, 경고) 목록. 오류가 하나라도 있으면 학습과 평가를 시작하지 않는다."""
    questions, answers = load_set(name)
    if name == "public":
        # 공식 공개 문항은 형식만 본다. 내용은 14주차에서 관리한다.
        try:
            validate_dataset(questions, answers)
        except ValueError as exc:
            return [f"형식 오류: {exc}"], []
        return [], []
    return check_items(questions, answers, held_out=HELD_OUT[name], training=name == "train")


def check_items(questions: list, answers: list, *, held_out: tuple[str, ...] = (),
                training: bool = False) -> tuple[list[str], list[str]]:
    """문항·정답 배열의 (오류, 경고) 목록. held_out은 질문이 겹치면 안 되는 세트 이름이다.
    training이면 첫 별칭이 본문에 없는 것도 오류로 본다(모델이 그대로 출력할 답이므로)."""
    try:
        gold = validate_dataset(questions, answers)  # 형식은 14주차 채점기가 본다.
    except ValueError as exc:
        return [f"형식 오류: {exc} {unpaired(questions, answers)}".rstrip()], []
    corpus = json.loads((shared.DATA_DIR / "corpus.json").read_text(encoding="utf-8"))
    documents = {doc["id"]: squeeze(doc["text"]) for doc in corpus}
    others = {}  # 정규화한 평가 질문 → "세트:id"
    for other in held_out:
        try:
            for question in load_set(other)[0]:
                others.setdefault(normalize(question["question"]), f"{other}:{question['id']}")
        except (KeyError, TypeError, AttributeError):
            return [f"{other} 세트에 형식 오류가 있어 질문을 대조하지 못했습니다. {other} 세트를 먼저 고치세요."], []
    errors, warnings, seen = [], [], {}
    for question in questions:
        item_id, item = question["id"], gold[question["id"]]
        key = normalize(question["question"])
        if key in seen:
            errors.append(f"[{item_id}] 세트 안에서 같은 질문: {seen[key]}")
        seen.setdefault(key, item_id)
        if key in others:
            errors.append(f"[{item_id}] 평가 문항과 같은 질문: {others[key]}")
        else:
            near = max(((difflib.SequenceMatcher(None, key, other).ratio(), label)
                        for other, label in others.items()), default=(0.0, ""))
            if near[0] >= SIMILARITY_LIMIT:
                warnings.append(f"[{item_id}] 평가 문항과 거의 같은 질문(유사도 {near[0]:.2f}): {near[1]}")
        if item["abstain"]:
            continue
        if "fact_sources" not in item:
            errors.append(f"[{item_id}] fact_sources 없음: 사실마다 근거 문서 id를 적으세요.")
            continue
        missing = [doc_id for doc_id in item["sources"] if doc_id not in documents]
        if missing:
            errors.append(f"[{item_id}] 참고 자료에 없는 문서 id: {', '.join(missing)}")
            continue
        for index, group in enumerate(item["expected"]):
            text = documents[item["fact_sources"][index]]
            if not any(squeeze(alias).rstrip(".") in text for alias in group):
                errors.append(f"[{item_id}] 사실 {index + 1}의 별칭이 근거 문서 본문에 없음: "
                              f"{group[0]} ({item['fact_sources'][index]})")
            elif squeeze(group[0]).rstrip(".") not in text:
                # 학습에서는 첫 별칭이 모델이 그대로 출력할 답이므로 본문 표기여야 한다.
                target_list = errors if training else warnings
                target_list.append(f"[{item_id}] 사실 {index + 1}의 첫 별칭이 근거 문서 본문에 없음: "
                                   f"{group[0]} ({item['fact_sources'][index]})")
        if question["category"] == "composite" and len(item["expected"]) == 1:
            warnings.append(f"[{item_id}] composite인데 사실이 하나")
    return errors, warnings


def counts(questions: list) -> dict[str, int]:
    """범주별 문항 수."""
    result = {"fact": 0, "composite": 0, "unknown": 0}
    for question in questions:
        result[question["category"]] += 1
    return result


def coverage(answers: list) -> dict[str, int]:
    """근거 문서별로 정답이 묻는 사실 수. 어느 문서의 학습 문항이 모자란지 볼 때 쓴다."""
    result = {}
    for item in answers:
        for doc_id in item.get("fact_sources", []):
            result[doc_id] = result.get(doc_id, 0) + 1
    return result


def target(item: dict) -> str:
    """모델이 그대로 출력하도록 가르칠 답. 사실마다 첫 번째 허용 표현을 쓰고 근거 문서는 나온 순서대로 한 번씩 적는다."""
    return json.dumps({
        "answers": [group[0] for group in item["expected"]],
        "sources": list(dict.fromkeys(item.get("fact_sources", []))),
        "abstain": item["abstain"],
    }, ensure_ascii=False)


def sft_rows(questions: list, answers: list) -> tuple[list[dict], list[str]]:
    """학습 문항을 하네스가 실제로 보낼 대화로 바꾸고 정답을 붙인다. (학습 예시, 제외한 문항과 이유)를 돌려준다."""
    import student_bot  # 하네스는 여기와 워커에서만 실행한다. 채점하는 프로세스는 이 함수를 부르지 않는다.

    gold = {item["id"]: item for item in answers}
    rows, skipped = [], []
    for question in questions:
        item = gold[question["id"]]
        documents = student_bot.retrieve(question["question"])
        found = {doc["id"] for doc in documents}
        missing = [doc_id for doc_id in dict.fromkeys(item.get("fact_sources", [])) if doc_id not in found]
        if missing:
            # 근거 문서가 빠진 대화로 정답을 가르치면 문서에 없는 답을 지어내도록 학습된다.
            skipped.append(f"{question['id']}: 검색 결과에 {', '.join(missing)} 없음")
            continue
        conversation = student_bot.messages(question["question"], documents)
        rows.append({"messages": conversation + [{"role": "assistant", "content": target(item)}]})
    return rows, skipped
