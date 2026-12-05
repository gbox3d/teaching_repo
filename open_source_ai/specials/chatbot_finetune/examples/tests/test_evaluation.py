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

from botkit import evaluation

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
ANSWERS =[{"id": "q-1", "expected": [["fake-model"]], "sources": ["doc-1"],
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

    def test_measure_prints_rows_summary_and_failure_table_per_set(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            reports = evaluation.measure("fake-model", {"valid": (QUESTIONS, ANSWERS),
                                                        "public": (QUESTIONS[:1], ANSWERS[:1])})
        text = output.getvalue()
        self.assertEqual({name: report["mean_score"] for name, report in reports.items()},
                         {"valid": 50.0, "public": 100.0})
        for expected in ("===== fake-model · valid 2문항 =====", "===== fake-model · public 1문항 =====",
                         "[q-2] unknown  점수 0.00  status=ok  실패: 답변 불가인데 답함 -100.00",
                         "    정답 답변 불가", "| 답변 불가인데 답함 | 1 | q-2 | 100.00 | 50.00 |",
                         "빠진 점수 합 50.00 + 전체 평균 50.00 = 100.00"):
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
                mock.patch.object(evaluation, "loaded_models", return_value=["wku-run-01:latest"]), \
                mock.patch.object(evaluation, "evaluate", return_value={"ok": True}) as evaluate, \
                contextlib.redirect_stdout(io.StringIO()) as output:
            report = evaluation.evaluate_model("wku-run-01", QUESTIONS, ANSWERS)
        self.assertEqual(report, {"ok": True, "loaded_models": ["wku-run-01:latest"]})
        unload_models.assert_called_once_with()
        self.assertEqual(output.getvalue(), "")
        self.assertEqual(evaluate.call_args.kwargs["worker_command"][-3:], ["-m", "botkit.worker", "wku-run-01"])

    def test_warns_when_the_harness_called_another_model(self):
        """MODEL 바꿔 끼우기가 먹지 않은 하네스는 다른 모델을 올린다. 평가 뒤 올라가 있는 모델로 알아챈다."""
        with mock.patch.object(evaluation, "unload_models", return_value=[]), \
                mock.patch.object(evaluation, "loaded_models", return_value=["wku-base:latest"]), \
                mock.patch.object(evaluation, "evaluate", return_value={"ok": True}), \
                contextlib.redirect_stdout(io.StringIO()) as output:
            report = evaluation.evaluate_model("wku-run-01", QUESTIONS, ANSWERS)
        self.assertEqual(report["loaded_models"], ["wku-base:latest"])
        self.assertIn("지정한 모델이 없습니다: wku-run-01 (올라가 있는 모델: wku-base:latest)", output.getvalue())

    def test_evaluation_continues_when_ollama_cannot_be_asked(self):
        with mock.patch.object(evaluation, "unload_models", side_effect=OSError("연결 거부")), \
                mock.patch.object(evaluation, "loaded_models", side_effect=OSError("연결 거부")), \
                mock.patch.object(evaluation, "evaluate", return_value={"ok": True}):
            self.assertEqual(evaluation.evaluate_model("wku-run-01", QUESTIONS, ANSWERS),
                             {"ok": True, "loaded_models": None})


class EvalSetTests(unittest.TestCase):
    def test_compact_progress_keeps_the_same_complete_report(self):
        from test_runs import report, row as result_row

        expected = report([result_row("q-1", 0.0), result_row("q-2", 100.0)])

        def evaluate_model(model, questions, answers, on_result):
            for result in expected["results"]:
                on_result(result)
            return expected

        for detailed in (False, True):
            with self.subTest(detailed=detailed), \
                    mock.patch.object(evaluation, "evaluate_model", side_effect=evaluate_model), \
                    contextlib.redirect_stdout(io.StringIO()) as output:
                actual = evaluation.measure("wku-base", {"valid": (QUESTIONS, ANSWERS)}, detailed=detailed)
                self.assertIs(actual["valid"], expected)
                text = output.getvalue()
                if detailed:
                    self.assertIn("[q-1]", text)
                    self.assertIn("실패 종류 표", text)
                else:
                    self.assertIn("valid 2문항 평가 중 .. 완료", text)
                    self.assertNotIn("[q-1]", text)
                    self.assertNotIn("실패 종류 표", text)

    def test_both_sets_are_checked_and_loaded(self):
        sets = evaluation.load_eval_sets()
        self.assertEqual(list(sets), list(evaluation.EVAL_SETS))
        for name, (questions, answers) in sets.items():
            self.assertEqual((questions, answers), evaluation.load_set(name))

    def test_errors_stop_before_evaluating(self):
        with mock.patch.object(evaluation, "check", return_value=(["[valid-01] 오류"], [])), \
                contextlib.redirect_stdout(io.StringIO()) as output, \
                self.assertRaisesRegex(SystemExit, "valid 문항의 오류를 고친 뒤 다시 실행하세요"):
            evaluation.load_eval_sets()
        self.assertIn("[valid-01] 오류", output.getvalue())

    def test_unreadable_set_stops_without_traceback(self):
        with mock.patch.object(evaluation, "check", side_effect=ValueError("문항 파일이 없습니다: x.json")), \
                self.assertRaisesRegex(SystemExit, "valid 문항 오류: 문항 파일이 없습니다"):
            evaluation.load_eval_sets()

    def test_expected_text_shows_first_aliases_or_abstain(self):
        self.assertEqual(evaluation.expected_text(ANSWERS[1]), "답변 불가")
        self.assertEqual(evaluation.expected_text({"expected": [["익산시", "익산"]], "sources": ["wku-location"],
                                                   "abstain": False}),
                         '{"answers": ["익산시"], "sources": ["wku-location"]}')


if __name__ == "__main__":
    unittest.main()
