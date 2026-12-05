"""하네스(student_bot)의 검색·메시지·후처리와 Ollama 요청 모양을 확인한다. Ollama를 부르지 않는다."""

import contextlib
import io
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import shared
import student_bot
from botkit import harness

WEEK14_BOT = (Path(__file__).resolve().parent / "../../../.." / "weeks" / "week14_chatbot_project"
              / "examples" / "src" / "student_bot" / "__init__.py")
QUESTION = "원광대학교는 어느 도시에 있나요?"


class HarnessTests(unittest.TestCase):
    def test_retrieve_returns_top_k_corpus_documents(self):
        corpus = json.loads((shared.DATA_DIR / "corpus.json").read_text(encoding="utf-8"))
        documents = student_bot.retrieve(QUESTION)
        self.assertEqual(len(documents), student_bot.TOP_K)
        self.assertTrue(all(doc in corpus for doc in documents))
        self.assertIn("wku-location", [doc["id"] for doc in documents])

    def test_messages_are_system_then_question_with_documents(self):
        documents = student_bot.retrieve(QUESTION)
        system, user = student_bot.messages(QUESTION, documents)
        self.assertEqual(system, {"role": "system", "content": student_bot.SYSTEM_PROMPT})
        self.assertEqual(user["role"], "user")
        body = json.loads(user["content"])
        self.assertEqual(body["question"], QUESTION)
        self.assertEqual(body["documents"],
                         [{"id": doc["id"], "title": doc["title"], "text": doc["text"]} for doc in documents])

    def test_postprocess_returns_dict_or_original_text(self):
        valid = '{"answers": ["익산시"], "sources": ["wku-location"], "abstain": false}'
        self.assertEqual(student_bot.postprocess(valid),
                         {"answers": ["익산시"], "sources": ["wku-location"], "abstain": False})
        self.assertEqual(student_bot.postprocess("익산시에 있습니다."), "익산시에 있습니다.")

    def test_answer_reads_model_name_at_call_time(self):
        reply = '{"answers": ["익산시"], "sources": ["wku-location"], "abstain": false}'
        opener = mock.Mock()
        opener.open.side_effect = lambda request, timeout: io.BytesIO(
            json.dumps({"message": {"content": reply}}).encode("utf-8"))
        with mock.patch.object(student_bot, "build_opener", return_value=opener), \
                mock.patch.object(student_bot, "MODEL", "wku-run-99"):
            response = student_bot.answer(QUESTION)
        self.assertEqual(shared.validate_response(response)["answers"], ["익산시"])
        request = opener.open.call_args.args[0]
        body = json.loads(request.data.decode("utf-8"))
        self.assertEqual(request.full_url, student_bot.OLLAMA_URL)
        self.assertEqual(body["model"], "wku-run-99")
        self.assertEqual(body["messages"], student_bot.messages(QUESTION, student_bot.retrieve(QUESTION)))
        self.assertEqual((body["stream"], body["think"], body["options"]["temperature"]), (False, False, 0))

    @unittest.skipUnless(WEEK14_BOT.is_file(), "14주차 폴더가 없는 곳에서는 대조하지 않는다")
    def test_system_prompt_is_the_week14_prompt(self):
        week14 = WEEK14_BOT.read_text(encoding="utf-8").replace("\r\n", "\n")
        self.assertIn(f'SYSTEM_PROMPT = """{student_bot.SYSTEM_PROMPT}"""', week14)


class HarnessFileTests(unittest.TestCase):
    """botkit.harness는 하네스 파일을 글자로만 읽는다."""

    def fake(self, source: str):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        path = Path(folder.name) / "__init__.py"
        path.write_bytes(source.encode("utf-8"))  # 줄바꿈을 바꾸지 않고 그대로 쓴다.
        return mock.patch.object(harness, "harness_path", return_value=path)

    def test_reads_the_shipped_harness(self):
        self.assertEqual(harness.harness_path(), Path(student_bot.__file__))
        self.assertEqual(harness.harness_model(), student_bot.MODEL)
        self.assertRegex(harness.harness_digest(), r"^[0-9a-f]{12}$")

    def test_model_line_is_read_without_running_the_file(self):
        with self.fake('raise RuntimeError("실행되면 안 된다")\nMODEL = "wku-run-09"\n'):
            self.assertEqual(harness.harness_model(), "wku-run-09")

    def test_last_model_line_wins_like_python(self):
        with self.fake('MODEL = "wku-run-01"\nMODEL = "wku-run-02"\n'):
            self.assertEqual(harness.harness_model(), "wku-run-02")

    def test_harness_saved_with_bom_is_read(self):
        with self.fake('\ufeffMODEL = "wku-run-03"\n'):
            self.assertEqual(harness.harness_model(), "wku-run-03")

    def test_missing_model_line_and_syntax_error_stop_with_guidance(self):
        with self.fake("TOP_K = 3\n"), self.assertRaisesRegex(SystemExit, 'MODEL = "이름" 줄이 없습니다'):
            harness.harness_model()
        with self.fake("MODEL = model_name()\n"), self.assertRaisesRegex(SystemExit, 'MODEL = "이름" 줄이 없습니다'):
            harness.harness_model()
        with self.fake("def answer(:\n"), self.assertRaisesRegex(SystemExit, "문법 오류"):
            harness.harness_model()

    def test_check_harness_accepts_the_shipped_harness(self):
        harness.check_harness()

    def test_check_harness_reports_a_harness_that_cannot_be_imported(self):
        for source, expected in (("import no_such_package_for_this_test\n", "no_such_package_for_this_test"),
                                 ("MODEL = 'a'\n", "answer(question) 함수가 없습니다")):
            with self.subTest(source=source):
                folder = tempfile.TemporaryDirectory()
                self.addCleanup(folder.cleanup)
                package = Path(folder.name) / "student_bot"
                package.mkdir()
                (package / "__init__.py").write_text(source, encoding="utf-8")
                output = io.StringIO()
                with mock.patch.dict(os.environ, {"PYTHONPATH": folder.name}), \
                        contextlib.redirect_stdout(output), \
                        self.assertRaisesRegex(SystemExit, "하네스.*불러오지 못했습니다"):
                    harness.check_harness()
                self.assertIn(expected, output.getvalue())

    def test_digest_ignores_line_endings(self):
        with self.fake('MODEL = "a"\nTOP_K = 3\n'):
            unix = harness.harness_digest()
        with self.fake('MODEL = "a"\r\nTOP_K = 3\r\n'):
            self.assertEqual(harness.harness_digest(), unix)

    def test_digest_ignores_the_model_value(self):
        with self.fake('MODEL = "wku-base"\nTOP_K = 3\n'):
            base = harness.harness_digest()
        with self.fake('MODEL = "hf.co/u/r"  # 제출할 이름\nTOP_K = 3\n'):
            self.assertEqual(harness.harness_digest(), base)
        with self.fake('MODEL = "wku-base"\nTOP_K = 4\n'):
            self.assertNotEqual(harness.harness_digest(), base)


if __name__ == "__main__":
    unittest.main()
