"""botkit.evaluation의 실패 분류와, 채점기 → 워커 → 하네스로 이어지는 실제 경로를 확인한다.
Ollama 대신 임시 폴더의 가짜 하네스를 워커에 끼운다."""

import contextlib
import io
import os
import subprocess
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path
from unittest import mock

from botkit import evaluation, ollama

SRC = Path(__file__).resolve().parents[1] / "src"

FAKE_HARNESS = textwrap.dedent('''
    """시험용 가짜 하네스. 현재 MODEL 값을 답으로 돌려준다."""
    print("import할 때 나오는 출력")  # 채점기와 주고받는 줄에 섞이면 안 된다.
    MODEL = "unset"
    TOP_K = 3


    def answer(question):
        print("answer 안의 출력")
        return {"answers": [MODEL], "sources": ["doc-1"], "abstain": False}
''')
QUESTIONS = [{"id": "q-1", "category": "fact", "question": "지금 끼운 모델 이름은 무엇인가요?"},
             {"id": "q-2", "category": "unknown", "question": "자료에 없는 것을 묻는 질문"}]
# compare가 출력할 수 있는 가장 작은 채점 결과
REPORT = {"warmups": [], "results": [], "total": 1, "mean_score": 0.0, "loaded_models": [],
          "categories": {name: {"count": 0, "mean_score": None} for name in ("fact", "composite", "unknown")}}
ANSWERS = [{"id": "q-1", "expected": [["fake-model"]], "sources": ["doc-1"],
            "abstain": False, "fact_sources": ["doc-1"]},
           {"id": "q-2", "expected": [], "sources": [], "abstain": True, "fact_sources": []}]


def row(score, status="ok", abstain_gold=False, abstain_response=False, answer_f1=1.0,
        answer_points=80.0, source_points=20.0, row_id="q"):
    return {"id": row_id, "score": score, "status": status, "gold": {"abstain": abstain_gold},
            "response": {"abstain": abstain_response},
            "subscores": {"answer_f1": answer_f1, "answer_points": answer_points, "source_points": source_points}}


class LostPointsTests(unittest.TestCase):
    def test_perfect_row_loses_nothing(self):
        self.assertEqual(evaluation.lost_points(row(100.0)), {})

    def test_status_decides_first(self):
        self.assertEqual(evaluation.lost_points(row(0.0, status="invalid_response")), {"형식 오류": 100.0})
        self.assertEqual(evaluation.lost_points(row(0.0, status="timeout")), {"시간 초과": 100.0})
        self.assertEqual(evaluation.lost_points(row(0.0, status="error")), {"실행 오류": 100.0})

    def test_abstain_mismatch(self):
        self.assertEqual(evaluation.lost_points(row(0.0, abstain_gold=True)), {"답변 불가인데 답함": 100.0})
        self.assertEqual(evaluation.lost_points(row(0.0, abstain_response=True)), {"답할 수 있는데 거절": 100.0})

    def test_no_matched_fact_goes_to_facts(self):
        lost = evaluation.lost_points(row(0.0, answer_f1=0.0, answer_points=0.0, source_points=0.0))
        self.assertEqual(lost, {"사실 누락·불필요한 답": 100.0})

    def test_partial_score_is_split_between_facts_and_sources(self):
        lost = evaluation.lost_points(row(63.33, answer_f1=2 / 3, answer_points=160 / 3, source_points=10.0))
        self.assertAlmostEqual(lost["사실 누락·불필요한 답"], 80 - 160 / 3)
        self.assertAlmostEqual(lost["출처 누락·불필요한 출처"], 10.0)

    def test_failure_table_accounts_for_every_lost_point(self):
        results = [row(100.0, row_id="a"), row(0.0, status="invalid_response", row_id="b"),
                   row(90.0, source_points=10.0, row_id="c")]
        table = evaluation.failure_table(results)
        self.assertEqual([kind for kind, _, _ in table], list(evaluation.KINDS))
        self.assertAlmostEqual(sum(lost for _, _, lost in table) + sum(r["score"] for r in results), 300.0)
        self.assertEqual(dict((kind, ids) for kind, ids, _ in table)["형식 오류"], ["b"])


class WorkerPathTests(unittest.TestCase):
    """실제 워커 프로세스를 띄운다. PYTHONPATH에 넣은 가짜 하네스가 설치된 student_bot보다 먼저 읽힌다."""

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        package = Path(folder.name) / "student_bot"
        package.mkdir()
        (package / "__init__.py").write_text(FAKE_HARNESS, encoding="utf-8")
        # 가짜 하네스 폴더를 맨 앞에 둔다. src를 함께 넣어 설치하지 않은 환경에서도 워커가 botkit을 찾는다.
        path = os.pathsep.join([folder.name, str(SRC), os.environ.get("PYTHONPATH", "")])
        # 시험은 실제 Ollama의 모델을 내리거나 조회하지 않는다.
        for patcher in (mock.patch.dict(os.environ, {"PYTHONPATH": path}),
                        mock.patch.object(evaluation, "unload_models", return_value=[]),
                        mock.patch.object(evaluation, "loaded_models", side_effect=OSError("시험에서는 조회하지 않는다"))):
            patcher.start()
            self.addCleanup(patcher.stop)

    def test_worker_swaps_in_the_model_and_keeps_prints_out_of_the_protocol(self):
        report = evaluation.evaluate_model("fake-model", QUESTIONS, ANSWERS)
        self.assertEqual([r["status"] for r in report["results"]], ["ok", "ok"])
        self.assertEqual(report["results"][0]["response"]["answers"], ["fake-model"])
        self.assertEqual(report["results"][0]["score"], 100.0)
        self.assertEqual(report["mean_score"], 50.0)  # 답변 불가 문항에 답했으므로 0점

    def test_other_model_name_changes_the_answer(self):
        report = evaluation.evaluate_model("other-model", QUESTIONS, ANSWERS)
        self.assertEqual(report["results"][0]["response"]["answers"], ["other-model"])
        self.assertEqual(report["results"][0]["score"], 0.0)

    def test_compare_prints_failure_and_comparison_tables(self):
        output = io.StringIO()
        with mock.patch.object(evaluation, "registered_models",
                               return_value={"fake-a:latest": "aaaaaaaaaaaa", "fake-b:latest": "bbbbbbbbbbbb"}), \
                mock.patch.object(evaluation, "fetch", return_value={"version": "0.0.0"}), \
                contextlib.redirect_stdout(output):
            reports = evaluation.compare(["fake-a", "fake-b"], "valid")
        text = output.getvalue()
        self.assertEqual(list(reports), ["fake-a", "fake-b"])
        self.assertEqual(reports["fake-a"]["total"], len(evaluation.load_set("valid")[0]))
        for expected in ("===== fake-a =====", "실패 종류 표", "비교 표 (valid ", "| fake-b |",
                         "- fake-a: 전체 평균", "Ollama ID aaaaaaaaaaaa", "- Ollama 버전: 0.0.0",
                         "    정답 답변 불가", '    정답 {"answers": [',
                         "- 하네스: src/student_bot/__init__.py (sha256 "):
            self.assertIn(expected, text)


class GradingProcessTests(unittest.TestCase):
    def test_evaluation_module_never_imports_the_harness(self):
        """채점하는 프로세스는 정답을 들고 있다. 학생 하네스의 코드는 워커에서만 실행되어야 한다."""
        code = ("import sys, botkit.evaluation, botkit.harness, botkit.data, botkit.ollama; "
                "botkit.harness.harness_model(); botkit.harness.harness_digest(); "
                "print('student_bot' in sys.modules)")
        result = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
        self.assertEqual(result.stdout.strip(), "False", result.stderr)

    def test_models_are_unloaded_before_each_evaluation(self):
        with mock.patch.object(evaluation, "unload_models", return_value=["qwen3.5:2b"]) as unload_models, \
                mock.patch.object(evaluation, "loaded_models", return_value=["wku-lora-01:latest"]), \
                mock.patch.object(evaluation, "evaluate", return_value={"ok": True}) as evaluate, \
                contextlib.redirect_stdout(io.StringIO()) as output:
            report = evaluation.evaluate_model("wku-lora-01", QUESTIONS, ANSWERS)
        self.assertEqual(report, {"ok": True, "loaded_models": ["wku-lora-01:latest"]})
        unload_models.assert_called_once_with()
        self.assertIn("qwen3.5:2b", output.getvalue())
        self.assertNotIn("경고", output.getvalue())
        self.assertEqual(evaluate.call_args.kwargs["worker_command"][-3:], ["-m", "botkit.worker", "wku-lora-01"])

    def test_warns_when_the_harness_called_another_model(self):
        """MODEL 바꿔 끼우기가 먹지 않은 하네스는 다른 모델을 올린다. 평가 뒤 올라가 있는 모델로 알아챈다."""
        with mock.patch.object(evaluation, "unload_models", return_value=[]), \
                mock.patch.object(evaluation, "loaded_models", return_value=["wku-base:latest"]), \
                mock.patch.object(evaluation, "evaluate", return_value={"ok": True}), \
                contextlib.redirect_stdout(io.StringIO()) as output:
            report = evaluation.evaluate_model("wku-lora-01", QUESTIONS, ANSWERS)
        self.assertEqual(report["loaded_models"], ["wku-base:latest"])
        self.assertIn("지정한 모델이 없습니다: wku-lora-01 (올라가 있는 모델: wku-base:latest)", output.getvalue())

    def test_evaluation_continues_when_ollama_cannot_be_asked(self):
        with mock.patch.object(evaluation, "unload_models", side_effect=OSError("연결 거부")), \
                mock.patch.object(evaluation, "loaded_models", side_effect=OSError("연결 거부")), \
                mock.patch.object(evaluation, "evaluate", return_value={"ok": True}):
            self.assertEqual(evaluation.evaluate_model("wku-lora-01", QUESTIONS, ANSWERS),
                             {"ok": True, "loaded_models": None})


class CompareGuardTests(unittest.TestCase):
    def test_same_model_listed_twice_is_measured_once(self):
        with mock.patch.object(evaluation, "registered_models", return_value={"a:latest": "x" * 12}), \
                mock.patch.object(evaluation, "check_harness"), \
                mock.patch.object(evaluation, "evaluate_model", return_value=REPORT) as evaluate_model, \
                mock.patch.object(evaluation, "fetch", return_value={"version": "0.0.0"}), \
                contextlib.redirect_stdout(io.StringIO()):
            evaluation.compare(["a", "a"], "valid")
        self.assertEqual(evaluate_model.call_count, 1)

    def test_unregistered_model_stops_before_evaluating(self):
        with mock.patch.object(evaluation, "registered_models", return_value={"wku-base:latest": "x" * 12}), \
                mock.patch.object(evaluation, "check_harness") as check_harness, \
                mock.patch.object(evaluation, "evaluate_model") as evaluate_model, \
                contextlib.redirect_stdout(io.StringIO()), \
                self.assertRaisesRegex(SystemExit, "Ollama에 없는 모델입니다: wku-lora-01"):
            evaluation.compare(["wku-base", "wku-lora-01"], "valid")
        evaluate_model.assert_not_called()
        check_harness.assert_not_called()

    def test_broken_harness_stops_before_evaluating(self):
        with mock.patch.object(evaluation, "registered_models", return_value={"wku-base:latest": "x" * 12}), \
                mock.patch.object(evaluation, "check_harness", side_effect=SystemExit("하네스를 불러오지 못했습니다")), \
                mock.patch.object(evaluation, "evaluate_model") as evaluate_model, \
                contextlib.redirect_stdout(io.StringIO()), \
                self.assertRaisesRegex(SystemExit, "하네스를 불러오지 못했습니다"):
            evaluation.compare(["wku-base"], "valid")
        evaluate_model.assert_not_called()

    def test_ollama_down_stops_with_guidance(self):
        with mock.patch.object(ollama, "fetch", side_effect=OSError("연결 거부")), \
                contextlib.redirect_stdout(io.StringIO()), \
                self.assertRaisesRegex(SystemExit, "Ollama에 연결하지 못했습니다"):
            evaluation.compare(["wku-base"], "valid")

    def test_unknown_set_name_stops(self):
        with contextlib.redirect_stdout(io.StringIO()), self.assertRaisesRegex(SystemExit, "평가 시작 오류"):
            evaluation.compare(["wku-base"], "mine")


if __name__ == "__main__":
    unittest.main()
