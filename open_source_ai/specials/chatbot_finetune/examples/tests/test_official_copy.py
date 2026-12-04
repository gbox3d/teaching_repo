"""src/shared가 14주차 shared 패키지의 사본 그대로인지 대조한다.
저장소 밖으로 이 폴더만 복사한 곳에는 14주차 원본이 없으므로 건너뛴다."""

import unittest
from pathlib import Path

EXAMPLES = Path(__file__).resolve().parents[1]
COPY = EXAMPLES / "src" / "shared"
ORIGINAL = EXAMPLES / "../../.." / "weeks" / "week14_chatbot_project" / "examples" / "src" / "shared"
FILES = ("__init__.py", "evaluation.py", "worker.py", "data/README.md",
         "data/corpus.json", "data/public_questions.json", "data/public_answers.json")


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8").replace("\r\n", "\n")


@unittest.skipUnless(ORIGINAL.is_dir(), "14주차 폴더가 없는 곳에서는 대조하지 않는다")
class OfficialCopyTests(unittest.TestCase):
    def test_files_match_week14(self):
        for name in FILES:
            with self.subTest(file=name):
                self.assertEqual(text(COPY / name), text(ORIGINAL / name),
                                 f"{name}이 14주차 원본과 다릅니다. 원본을 다시 복사하세요.")

    def test_copy_has_no_other_code_or_data(self):
        copied = {path.relative_to(COPY).as_posix() for path in COPY.rglob("*")
                  if path.is_file() and "__pycache__" not in path.parts}
        self.assertEqual(copied, set(FILES), "사본 폴더에는 14주차에서 복사한 파일만 둡니다.")


if __name__ == "__main__":
    unittest.main()
