"""data/의 학습·검증 문항 예시와 botkit.data의 검사·학습 예시 만들기를 확인한다. GPU와 Ollama가 필요 없다."""

import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import shared
import student_bot
from botkit import data
from shared.evaluation import score_response


class ShippedDataTests(unittest.TestCase):
    """저장소에 든 예시 문항이 검사를 통과하는지 본다. 문항 수는 고정하지 않는다."""

    def test_sets_pass_check_without_errors_or_warnings(self):
        for name in data.SETS:
            with self.subTest(set=name):
                self.assertEqual(data.check(name), ([], []))

    def test_training_answers_score_100(self):
        for name in ("train", "valid"):
            for item in data.load_set(name)[1]:
                with self.subTest(id=item["id"]):
                    response = json.loads(data.target(item))
                    self.assertEqual(score_response(response, item)["score"], 100.0)

    def test_training_questions_become_examples_or_are_reported_as_skipped(self):
        questions, answers = data.load_set("train")
        rows, skipped = data.sft_rows(questions, answers)
        # 검색이 근거 문서를 놓친 문항은 빠지고, 빠진 문항은 id와 이유가 남는다.
        self.assertEqual(len(rows) + len(skipped), len(questions))
        ids = {question["id"] for question in questions}
        for line in skipped:
            self.assertIn(line.split(":")[0], ids)
            self.assertIn("검색 결과에", line)
        first = rows[0]["messages"]
        self.assertEqual([message["role"] for message in first], ["system", "user", "assistant"])
        self.assertEqual(first[:2], student_bot.messages(
            questions[0]["question"], student_bot.retrieve(questions[0]["question"])))
        self.assertEqual(json.loads(first[2]["content"]),
                         {"answers": [group[0] for group in answers[0]["expected"]],
                          "sources": answers[0]["sources"], "abstain": False})

    def test_counts_and_coverage(self):
        questions, answers = data.load_set("train")
        self.assertEqual(sum(data.counts(questions).values()), len(questions))
        corpus = json.loads((shared.DATA_DIR / "corpus.json").read_text(encoding="utf-8"))
        self.assertEqual(set(data.coverage(answers)), {doc["id"] for doc in corpus})


class CheckTests(unittest.TestCase):
    """문항을 고쳤을 때 검사가 무엇을 오류·경고로 잡는지 본다. 임시 폴더의 사본으로 시험한다."""

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)
        for name in ("train", "valid"):
            self.write(name, *data.load_set(name))
        patcher = mock.patch.object(data, "DATA_DIR", self.folder)
        patcher.start()
        self.addCleanup(patcher.stop)

    def write(self, name: str, questions: list, answers: list) -> None:
        for file, items in zip(data.SETS[name], (questions, answers)):
            (self.folder / file).write_text(json.dumps(items, ensure_ascii=False), encoding="utf-8")

    def add(self, name: str, question: str, expected: list, source: str = "wku-location") -> None:
        questions, answers = data.load_set(name)
        questions.append({"id": "new-01", "category": "fact", "question": question})
        answers.append({"id": "new-01", "expected": expected, "sources": [source],
                        "abstain": False, "fact_sources": [source] * len(expected)})
        self.write(name, questions, answers)

    def test_copies_pass(self):
        self.assertEqual(data.check("train"), ([], []))

    def test_same_question_as_evaluation_set_is_error(self):
        public = data.load_set("public")[0][0]
        self.add("train", public["question"], [["익산시"]])
        errors, _ = data.check("train")
        self.assertEqual(len(errors), 1)
        self.assertIn("평가 문항과 같은 질문: public:public-01", errors[0])

    def test_train_question_from_valid_set_is_error(self):
        valid = data.load_set("valid")[0][0]
        self.add("train", valid["question"], [["익산시"]])
        self.assertIn(f"valid:{valid['id']}", data.check("train")[0][0])

    def test_nearly_same_question_is_warning(self):
        public = data.load_set("public")[0][0]
        self.add("train", public["question"].replace("답해 주세요", "알려 주세요"), [["익산시"]])
        errors, warnings = data.check("train")
        self.assertEqual(errors, [])
        self.assertEqual(len(warnings), 1)
        self.assertIn("평가 문항과 거의 같은 질문", warnings[0])

    def test_duplicate_question_in_set_is_error(self):
        first = data.load_set("train")[0][0]
        self.add("train", first["question"], [["익산시"]])
        self.assertIn(f"세트 안에서 같은 질문: {first['id']}", data.check("train")[0][0])

    def test_alias_missing_from_document_is_error(self):
        self.add("train", "원광대학교 캠퍼스가 있는 광역시 이름을 알려 주세요.", [["서울특별시"]])
        self.assertIn("별칭이 근거 문서 본문에 없음", data.check("train")[0][0])

    def test_first_alias_outside_document_is_error_for_training(self):
        self.add("train", "원광대학교가 자리한 기초자치단체 이름을 알려 주세요.", [["익산 시내", "익산시"]])
        errors, warnings = data.check("train")
        self.assertEqual(warnings, [])
        self.assertEqual(len(errors), 1)
        self.assertIn("첫 별칭이 근거 문서 본문에 없음", errors[0])

    def test_first_alias_outside_document_is_warning_for_validation(self):
        self.add("valid", "원광대학교가 자리한 기초자치단체 이름을 알려 주세요.", [["익산 시내", "익산시"]])
        errors, warnings = data.check("valid")
        self.assertEqual(errors, [])
        self.assertEqual(len(warnings), 1)
        self.assertIn("첫 별칭이 근거 문서 본문에 없음", warnings[0])

    def test_missing_fact_sources_is_error(self):
        questions, answers = data.load_set("train")
        known = next(item for item in answers if not item["abstain"])
        del known["fact_sources"]
        self.write("train", questions, answers)
        self.assertIn(f"[{known['id']}] fact_sources 없음", data.check("train")[0][0])

    def test_format_error_names_unpaired_ids(self):
        questions, answers = data.load_set("train")
        self.write("train", questions, answers[1:])
        errors, _ = data.check("train")
        self.assertEqual(len(errors), 1)
        self.assertIn("형식 오류", errors[0])
        self.assertIn(f"정답이 없는 질문 id: {answers[0]['id']}", errors[0])

    def test_broken_json_names_the_file(self):
        (self.folder / "train_answers.json").write_text("[{]", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "train_answers.json 파일을 JSON으로 읽지 못했습니다"):
            data.load_set("train")

    def test_missing_file_and_unknown_set(self):
        (self.folder / "valid_questions.json").unlink()
        with self.assertRaisesRegex(ValueError, "문항 파일이 없습니다"):
            data.load_set("valid")
        with self.assertRaisesRegex(ValueError, "train, valid, public"):
            data.load_set("mine")

    def test_broken_validation_file_is_reported_while_checking_train(self):
        questions, answers = data.load_set("valid")
        questions[0] = {"id": questions[0]["id"], "category": "fact", "qustion": "키 오타"}
        self.write("valid", questions, answers)
        errors, _ = data.check("train")
        self.assertEqual(len(errors), 1)
        self.assertIn("valid 세트에 형식 오류가 있어", errors[0])
        self.assertIn("형식 오류", data.check("valid")[0][0])

    def test_check_items_takes_arrays_from_outside_the_kit(self):
        """파일로 두지 않은 문항(예: 강의자의 비공개 문항)도 같은 검사를 받는다."""
        questions = [{"id": "x-1", "category": "fact", "question": "원광대학교 우편번호를 숫자로만 알려 주세요."},
                     {"id": "x-2", "category": "fact", "question": data.load_set("public")[0][0]["question"]}]
        answers = [{"id": "x-1", "expected": [["54538"]], "sources": ["wku-location"],
                    "abstain": False, "fact_sources": ["wku-location"]},
                   {"id": "x-2", "expected": [["익산시"]], "sources": ["wku-location"],
                    "abstain": False, "fact_sources": ["wku-location"]}]
        self.assertEqual(data.check_items(questions[:1], answers[:1]), ([], []))
        errors, _ = data.check_items(questions, answers, held_out=("train", "valid", "public"))
        self.assertEqual(len(errors), 1)
        self.assertIn("[x-2] 평가 문항과 같은 질문: public:public-01", errors[0])

    def test_question_is_skipped_when_search_misses_its_document(self):
        questions, answers = data.load_set("train")
        with mock.patch.object(student_bot, "retrieve", return_value=[]):
            rows, skipped = data.sft_rows(questions, answers)
        known = [item["id"] for item in answers if not item["abstain"]]
        self.assertEqual(len(skipped), len(known))
        self.assertIn(f"{known[0]}: 검색 결과에", skipped[0])
        self.assertEqual(len(rows), len(questions) - len(known))


if __name__ == "__main__":
    unittest.main()
