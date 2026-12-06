"""botkit.commands의 명령 순서와 인수를 확인한다. 학습·평가·Ollama는 가짜로 바꾸고 run 기록은 임시 폴더에 쓴다."""

import contextlib
import io
import json
import sys
import unittest
from pathlib import Path
from unittest import mock

import shared
import student_bot
from botkit import commands, data, runs, training
from test_runs import TRAINING, RunsTestCase, report, row

SETS = {"valid": ([], []), "public": ([], [])}  # load_eval_sets를 가짜로 바꿀 때 돌려줄 값


def run_command(function, *args) -> str:
    """명령을 uv run <명령> <인수>처럼 부르고 출력을 돌려준다."""
    output = io.StringIO()
    with mock.patch.object(sys, "argv", [function.__name__, *args]), contextlib.redirect_stdout(output):
        function()
    return output.getvalue()


class CheckCommandTests(RunsTestCase):
    def test_category_typo_is_reported_as_format_error(self):
        questions, answers = data.load_set("train")  # 학생이 문항을 더해도 맞도록 개수를 고정하지 않는다.
        questions.append({"id": "train-typo", "category": "unkown", "question": "새 질문입니다."})
        answers.append({"id": "train-typo", "expected": [], "sources": [], "abstain": True, "fact_sources": []})
        self.write("train_questions.json", questions)
        self.write("train_answers.json", answers)
        output = io.StringIO()
        with contextlib.redirect_stdout(output), self.assertRaises(SystemExit):
            commands.check()
        text = output.getvalue()
        self.assertIn(f"[train] {len(questions)}문항 · 오류 1건", text)
        self.assertIn("오류 형식 오류: category는 fact, composite, unknown 중 하나여야 합니다.", text)
        self.assertIn("오류를 고친 뒤 다시 실행하세요", text)

    def test_check_shows_what_changed_since_the_last_run(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.record("run-00", [row("valid-01", 0.0)])
        questions, answers = data.load_set("train")
        self.write("train_questions.json", questions[:-1])
        self.write("train_answers.json", answers[:-1])
        text = run_command(commands.check)
        self.assertIn("마지막 run(run-00) 이후 바뀐 문항", text)
        self.assertIn(f"학습 문항: 뺌 1({questions[-1]['id']})", text)
        self.assertIn("검증 문항: 바뀐 것 없음", text)
        self.assertNotIn("학습 설정: ", text)  # run-00은 학습하지 않아 견줄 설정이 없다.
        self.assertIn("학습 설정(training.toml): epochs ", text)
        self.assertIn("다음 run은 run-01(wku-run-01)입니다.", text)

    def test_check_shows_settings_changed_since_the_last_trained_run(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.record("run-01", [row("valid-01", 0.0)], training={**TRAINING, "epochs": 5})
        text = run_command(commands.check)
        self.assertIn(f"학습 설정: epochs 5 → {training.load_settings()['epochs']}", text)


class TrainCommandTests(RunsTestCase):
    def setUp(self):
        super().setUp()
        with contextlib.redirect_stdout(io.StringIO()):
            self.record("run-00", [row("valid-01", 0.0)], note="학습 전 기본 모델")
        self.gguf = {"file": "outputs/wku-run-01/wku-run-01.gguf", "bytes": 994_000_000, "sha256": "1" * 64}
        stats = {key: value for key, value in TRAINING.items() if key != "skipped"}
        patches = {
            "require_ready": mock.patch.object(training, "require_ready"),
            "training_rows": mock.patch.object(training, "training_rows",
                                               return_value=(["예시"], ["train-25: 검색 결과에 wku-symbols 없음"])),
            "train": mock.patch.object(training, "train",
                                       side_effect=lambda name, rows, settings: {**stats, "gguf": self.gguf}),
            "load_eval_sets": mock.patch.object(commands, "load_eval_sets", return_value=SETS),
            "check_harness": mock.patch.object(commands, "check_harness"),
            "measure": mock.patch.object(commands, "measure", return_value={
                "valid": report([row("valid-01", 100.0)]), "public": report([row("public-01", 50.0)])}),
            "ollama_version": mock.patch.object(commands, "ollama_version", return_value="0.0.0"),
        }
        self.mocks = {name: patcher.start() for name, patcher in patches.items()}
        for patcher in patches.values():
            self.addCleanup(patcher.stop)

    def test_train_records_the_next_run_and_compares_with_the_previous_one(self):
        text = run_command(commands.train, "unknown", "문항", "더함")
        self.mocks["require_ready"].assert_called_once_with("wku-run-01")
        self.mocks["train"].assert_called_once_with("wku-run-01", ["예시"], training.load_settings())
        self.mocks["measure"].assert_called_once_with("wku-run-01", SETS, detailed=False)
        result = runs.load("run-01")
        self.assertEqual(result["note"], "unknown 문항 더함")
        self.assertEqual(result["gguf"], self.gguf)
        self.assertEqual(result["training"]["skipped"], ["train-25: 검색 결과에 wku-symbols 없음"])
        self.assertIn("run-01 시작: 모델 wku-run-01, 메모 unknown 문항 더함", text)
        self.assertIn("학습 설정(training.toml): epochs ", text)
        self.assertIn("학습 완료: run-01 (wku-run-01)", text)
        self.assertIn("valid: 100.00/100 (run-00 대비 +100.00)", text)
        self.assertIn("상세 결과: runs/run-01/README.md", text)
        self.assertIn("자세한 비교: uv run compare 0 1", text)
        self.assertNotIn("실패 종류 표", text)
        self.assertNotIn("===== run-00 → run-01 =====", text)
        self.assertEqual(result["sets"], self.mocks["measure"].return_value)
        self.assertIn("| [run-01](run-01/README.md) | unknown 문항 더함 |",
                      (runs.RUNS_DIR / "README.md").read_text(encoding="utf-8"))
        self.assertEqual(runs.next_run(), "run-02")

        # 검증 문항을 바꾼 다음 run에는 이전 평균과의 차이를 붙이지 않는다.
        self.mocks["measure"].return_value["valid"]["results"][0]["question"] = "바뀐 검증 질문"
        text = run_command(commands.train, "검증 문항 변경")
        self.assertIn("valid: 100.00/100 (평가 문항 변경)", text)
        self.assertIn("public: 50.00/100 (run-01 대비 +0.00)", text)

    def test_errors_in_the_evaluation_sets_stop_before_training(self):
        self.mocks["load_eval_sets"].side_effect = SystemExit("valid 문항의 오류를 고친 뒤 다시 실행하세요.")
        with self.assertRaisesRegex(SystemExit, "valid 문항의 오류"):
            run_command(commands.train)
        self.mocks["train"].assert_not_called()

    def test_settings_errors_stop_before_training(self):
        with mock.patch.object(training, "load_settings", side_effect=SystemExit("training.toml을 읽지 못했습니다.")), \
                self.assertRaisesRegex(SystemExit, "training.toml"):
            run_command(commands.train)
        self.mocks["require_ready"].assert_not_called()
        self.mocks["train"].assert_not_called()

    def test_interrupted_evaluation_leaves_no_record(self):
        self.mocks["measure"].side_effect = KeyboardInterrupt
        with self.assertRaisesRegex(SystemExit, "run-01 기록은 남기지 않았습니다"):
            run_command(commands.train)
        self.assertEqual(runs.runs(), ["run-00"])
        self.assertEqual(runs.next_run(), "run-01")


class CompareCommandTests(RunsTestCase):
    def setUp(self):
        super().setUp()
        with contextlib.redirect_stdout(io.StringIO()):
            for run in ("run-00", "run-01", "run-02"):
                self.record(run, [row("valid-01", 0.0)])
        patcher = mock.patch.object(runs, "print_comparison")
        self.print_comparison = patcher.start()
        self.addCleanup(patcher.stop)

    def test_arguments_pick_the_runs(self):
        for args, expected in (((), ("run-01", "run-02")), (("1",), ("run-00", "run-01")),
                               (("0", "run-02"), ("run-00", "run-02"))):
            with self.subTest(args=args):
                run_command(commands.compare, *args)
                self.assertEqual(self.print_comparison.call_args.args, expected)

    def test_bad_arguments_stop_with_guidance(self):
        for args, message in ((("0",), "run-00보다 앞선 run이 없습니다"), (("9",), "run 기록이 없습니다: 9"),
                              (("1", "2", "3"), "사용법: uv run compare")):
            with self.subTest(args=args), self.assertRaisesRegex(SystemExit, message):
                run_command(commands.compare, *args)

    def test_needs_two_runs(self):
        for run in ("run-01", "run-02"):
            for path in (runs.RUNS_DIR / run).rglob("*"):
                if path.is_file():
                    path.unlink()
        with self.assertRaisesRegex(SystemExit, "비교할 run이 둘 이상 있어야 합니다. 있는 run: run-00"):
            run_command(commands.compare)


class ChatCommandTests(RunsTestCase):
    def setUp(self):
        super().setUp()
        with contextlib.redirect_stdout(io.StringIO()):
            for run in ("run-00", "run-01"):
                self.record(run, [row("valid-01", 0.0)])
        registered = {"wku-base:latest": "a" * 12, "wku-run-01:latest": "b" * 12, "hf.co/someone/bot:latest": "c" * 12}
        for patcher in (mock.patch.object(commands, "require_ollama", return_value=registered),
                        mock.patch.object(student_bot, "MODEL", student_bot.MODEL)):  # 시험 뒤 원래 값으로 돌린다.
            patcher.start()
            self.addCleanup(patcher.stop)

    def chat_model(self, *args) -> tuple[str, str]:
        with mock.patch.object(shared, "chat") as start_chat:
            text = run_command(commands.chat, *args)
        start_chat.assert_called_once_with()
        return student_bot.MODEL, text

    def test_chat_uses_the_latest_run_or_the_named_one(self):
        self.assertEqual(self.chat_model(), ("wku-run-01", "대화 모델: wku-run-01 (run-01)\n"))
        self.assertEqual(self.chat_model("0")[0], "wku-base")
        self.assertEqual(self.chat_model("hf.co/someone/bot")[0], "hf.co/someone/bot")

    def test_missing_model_stops(self):
        with self.assertRaisesRegex(SystemExit, "Ollama에 other 모델이 없습니다"):
            self.chat_model("other")


class VerifyCommandTests(RunsTestCase):
    def setUp(self):
        super().setUp()
        with contextlib.redirect_stdout(io.StringIO()):
            self.record("run-00", [row("valid-01", 0.0)])
            self.record("run-01", [row("valid-01", 100.0)], public=[row("public-01", 50.0)])
        self.patches = {
            "harness_model": mock.patch.object(commands, "harness_model", return_value="hf.co/someone/bot"),
            "require_ollama": mock.patch.object(commands, "require_ollama",
                                                return_value={"hf.co/someone/bot:latest": "c" * 12}),
            "model_sha256": mock.patch.object(commands, "model_sha256", return_value="run-01" * 8),
            "load_eval_sets": mock.patch.object(commands, "load_eval_sets", return_value=SETS),
            "check_harness": mock.patch.object(commands, "check_harness"),
            "measure": mock.patch.object(commands, "measure", return_value={
                "valid": report([row("valid-01", 100.0)]), "public": report([row("public-01", 40.0)])}),
        }
        self.mocks = {name: patcher.start() for name, patcher in self.patches.items()}
        for patcher in self.patches.values():
            self.addCleanup(patcher.stop)

    def test_downloaded_model_is_matched_to_its_run_and_measured_again(self):
        text = run_command(commands.verify)
        self.mocks["measure"].assert_called_once_with("hf.co/someone/bot", SETS)
        self.assertIn("run 기록과 대조: run-01의 GGUF와 같습니다.", text)
        self.assertIn("| valid | 100.00 | 100.00 | +0.00 |", text)
        self.assertIn("| public | 40.00 | 50.00 | -10.00 |", text)
        self.assertIn("- 내려받을 이름: hf.co/someone/bot", text)
        self.assertIn(f"- GGUF sha256: {'run-01' * 8}", text)
        self.assertNotIn("주의", text)

    def test_local_name_and_unknown_file_are_reported(self):
        self.mocks["harness_model"].return_value = "wku-run-01"
        self.mocks["require_ollama"].return_value = {"wku-run-01:latest": "b" * 12}
        self.mocks["model_sha256"].return_value = "f" * 64
        text = run_command(commands.verify)
        self.assertIn("주의: 이 PC에만 있는 이름입니다.", text)
        self.assertIn("경고: 어느 run의 GGUF와도 같지 않습니다.", text)
        self.assertIn("| valid | 100.00 | - | - |", text)

    def test_folder_without_run_records_skips_the_match(self):
        with mock.patch.object(runs, "runs", return_value=[]):
            text = run_command(commands.verify)
        self.assertIn("run 기록과 대조: 이 폴더에 run 기록(runs/)이 없어 건너뜁니다.", text)
        self.assertNotIn("경고", text)
        self.assertIn("| public | 40.00 | - | - |", text)

    def test_model_must_be_pulled_first(self):
        self.mocks["require_ollama"].return_value = {}
        with self.assertRaisesRegex(SystemExit, "ollama pull hf.co/someone/bot으로 받은 뒤"):
            run_command(commands.verify)
        self.mocks["measure"].assert_not_called()


class PrepareCommandTests(RunsTestCase):
    def setUp(self):
        super().setUp()
        gguf = self.root / "wku-base.gguf"
        gguf.write_bytes(b"gguf")
        patches = (mock.patch.object(training, "prepare_base", return_value=gguf),
                   mock.patch.object(training, "ROOT", self.root),
                   mock.patch.object(commands, "load_eval_sets", return_value=SETS),
                   mock.patch.object(commands, "check_harness"),
                   mock.patch.object(commands, "ollama_version", return_value="0.0.0"))
        for patcher in patches:
            patcher.start()
            self.addCleanup(patcher.stop)

    def test_prepare_records_the_baseline_once(self):
        reports = {"valid": report([row("valid-01", 0.0)]), "public": report([row("public-01", 50.0)])}
        with mock.patch.object(commands, "measure", return_value=reports) as measure:
            text = run_command(commands.prepare)
            measure.assert_called_once_with("wku-base", SETS, detailed=False)
            self.assertIn("[4/4] 기준 모델 평가와 기록: run-00", text)
            self.assertIn("준비 완료: wku-base", text)
            self.assertIn("상세 결과: runs/run-00/README.md", text)
            self.assertIn("다음: uv run check", text)
            self.assertNotIn("실험 표", text)
            result = runs.load("run-00")
            self.assertIsNone(result["training"])
            self.assertEqual(result["gguf"]["file"], "wku-base.gguf")
            self.assertEqual(result["sets"], reports)
            text = run_command(commands.prepare)
            self.assertIn("기존 기록 사용: runs/run-00/", text)
            measure.assert_called_once()


if __name__ == "__main__":
    unittest.main()
