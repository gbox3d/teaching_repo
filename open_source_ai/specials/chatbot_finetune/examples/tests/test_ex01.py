"""ex01이 형식 오류를 traceback 없이 알리는지 확인한다. 임시 폴더의 문항 사본으로 시험한다."""

import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import ex01_data
from botkit import data


class Ex01Tests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)
        for name in ("train", "valid"):
            for file, items in zip(data.SETS[name], data.load_set(name)):
                (self.folder / file).write_text(json.dumps(items, ensure_ascii=False), encoding="utf-8")
        patcher = mock.patch.object(data, "DATA_DIR", self.folder)
        patcher.start()
        self.addCleanup(patcher.stop)

    def run_ex01(self) -> str:
        output = io.StringIO()
        with contextlib.redirect_stdout(output), self.assertRaises(SystemExit):
            ex01_data.main()
        return output.getvalue()

    def test_category_typo_is_reported_as_format_error(self):
        questions, answers = data.load_set("train")
        questions.append({"id": "train-41", "category": "unkown", "question": "새 질문입니다."})
        answers.append({"id": "train-41", "expected": [], "sources": [], "abstain": True, "fact_sources": []})
        (self.folder / "train_questions.json").write_text(json.dumps(questions, ensure_ascii=False), encoding="utf-8")
        (self.folder / "train_answers.json").write_text(json.dumps(answers, ensure_ascii=False), encoding="utf-8")
        text = self.run_ex01()
        self.assertIn("[train] 41문항 · 오류 1건", text)
        self.assertIn("오류 형식 오류: category는 fact, composite, unknown 중 하나여야 합니다.", text)
        self.assertIn("오류를 고친 뒤 다시 실행하세요", text)


if __name__ == "__main__":
    unittest.main()
