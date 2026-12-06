"""botkit.runs의 run 번호, 기록 파일, 실험 표, 두 run 비교를 확인한다. 임시 폴더에서 시험한다. GPU와 Ollama가 필요 없다."""

import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from botkit import data, runs

GOLD = {"expected": [["답"]], "sources": ["doc"], "abstain": False, "fact_sources": ["doc"]}


def row(question_id: str, score: float, question: str | None = None) -> dict:
    """채점 결과 한 행. 점수의 80%는 사실, 20%는 출처 점수로 나눈다."""
    return {"id": question_id, "category": "fact", "question": question or f"{question_id} 질문입니다",
            "gold": GOLD, "response": {"answers": ["답"] if score else [], "sources": ["doc"], "abstain": False},
            "score": score, "status": "ok", "error": None, "latency": 0.1,
            "subscores": {"answer_f1": score / 100, "answer_points": 0.8 * score, "source_points": 0.2 * score}}


def report(rows: list[dict]) -> dict:
    mean = sum(item["score"] for item in rows) / len(rows)
    empty = {"count": 0, "mean_score": None}
    return {"results": rows, "total": len(rows), "mean_score": mean, "warmups": [{"status": "ok"}],
            "categories": {"fact": {"count": len(rows), "mean_score": mean}, "composite": empty, "unknown": empty},
            "elapsed_seconds": 1.0, "loaded_models": []}


TRAINING = {"examples": 39, "epochs": 3, "learning_rate": 2e-4, "rank": 16, "max_length": 1024,
            "device": "cuda", "steps": 30, "loss": 0.1184, "seconds": 35.1, "skipped": ["train-25: 검색 결과에 없음"]}


def quiet():
    return contextlib.redirect_stdout(io.StringIO())


class RunsTestCase(unittest.TestCase):
    """runs/와 data/를 임시 폴더로 바꾼다. data/에는 저장소의 예시 문항을 복사한다."""

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.data_dir = self.root / "data"
        self.data_dir.mkdir()
        for name in runs.SNAPSHOT_SETS:
            for file, items in zip(data.SETS[name], data.load_set(name)):
                self.write(file, items)
        for patcher in (mock.patch.object(runs, "RUNS_DIR", self.root / "runs"),
                        mock.patch.object(runs, "COMPARE_DIR", self.root / "outputs" / "compare"),
                        mock.patch.object(runs, "DATA_DIR", self.data_dir),
                        mock.patch.object(data, "DATA_DIR", self.data_dir)):
            patcher.start()
            self.addCleanup(patcher.stop)

    def write(self, file: str, items: list) -> None:
        (self.data_dir / file).write_text(json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")

    def record(self, run: str, valid: list[dict], public: list[dict] | None = None, training=TRAINING,
               note: str = "메모") -> Path:
        reports = {"valid": report(valid), "public": report(public or [row("public-01", 50.0)])}
        gguf = {"file": f"outputs/{runs.model_name(run)}/{runs.model_name(run)}.gguf", "bytes": 994_000_000,
                "sha256": run * 8}
        return runs.record(run, note=note, snapshot=runs.read_snapshot(), reports=reports, gguf=gguf,
                           harness="abcdef123456", ollama="0.0.0", training=None if run == runs.BASE_RUN else training)


class NumberingTests(RunsTestCase):
    def test_first_run_is_01_and_numbers_keep_growing(self):
        self.assertEqual(runs.runs(), [])
        self.assertEqual(runs.next_run(), "run-01")
        self.record("run-00", [row("valid-01", 0.0)])
        self.assertEqual(runs.next_run(), "run-01")
        (runs.RUNS_DIR / "run-07").mkdir()  # 기록이 끝나지 않은 폴더도 번호를 차지한다.
        (runs.RUNS_DIR / "notes").mkdir()
        self.assertEqual(runs.next_run(), "run-08")
        self.assertEqual(runs.runs(), ["run-00"])

    def test_model_names(self):
        self.assertEqual(runs.model_name("run-00"), "wku-base")
        self.assertEqual(runs.model_name("run-12"), "wku-run-12")

    def test_resolve_and_previous(self):
        for run in ("run-00", "run-01", "run-03"):
            self.record(run, [row("valid-01", 0.0)])
        for text in ("3", "03", "run-03"):
            self.assertEqual(runs.resolve(text), "run-03")
        with self.assertRaisesRegex(SystemExit, "run 기록이 없습니다: 2. 있는 run: run-00, run-01, run-03"):
            runs.resolve("2")
        self.assertEqual(runs.previous("run-03"), "run-01")
        self.assertIsNone(runs.previous("run-00"))


class RecordTests(RunsTestCase):
    def test_record_writes_result_card_and_data_copy(self):
        with quiet():
            self.record("run-00", [row("valid-01", 0.0)], note="학습 전 기본 모델")
            folder = self.record("run-01", [row("valid-01", 100.0)], note="예시 문항 그대로")
        self.assertEqual(sorted(path.name for path in folder.iterdir()), ["README.md", "data", "result.json"])
        self.assertEqual(sorted(path.name for path in (folder / "data").iterdir()),
                         sorted(file for name in runs.SNAPSHOT_SETS for file in data.SETS[name]))
        self.assertFalse(list(runs.RUNS_DIR.glob("*.part")))
        result = runs.load("run-01")
        self.assertEqual((result["model"], result["note"]), ("wku-run-01", "예시 문항 그대로"))
        self.assertEqual(result["training"]["questions"], len(data.load_set("train")[0]))
        self.assertEqual(sum(result["training"]["categories"].values()), result["training"]["questions"])
        self.assertEqual(result["sets"]["valid"]["mean_score"], 100.0)
        card = (folder / "README.md").read_text(encoding="utf-8")
        self.assertTrue(card.startswith("---\nlicense: apache-2.0\n"))
        self.assertIn("base_model: Qwen/Qwen2.5-0.5B-Instruct", card)
        self.assertIn(f"sha256 `{'run-01' * 8}`", card)
        self.assertIn("| valid | 1 | 100.00 | 100.00 | - | - |", card)
        base = (runs.RUNS_DIR / "run-00" / "README.md").read_text(encoding="utf-8")
        self.assertTrue(base.startswith("# run-00 학습 전 기본 모델"))
        self.assertIn("### valid 실패한 문항", base)
        self.assertIn("- `valid-01` fact, 0.00점, 사실 누락·불필요한 답 -100.00", base)

    def test_record_keeps_the_data_read_when_the_run_started(self):
        snapshot = runs.read_snapshot()
        questions, answers = data.load_set("train")
        self.write("train_questions.json", questions[:-1])  # 학습 중에 문항을 고친 경우
        with quiet():
            runs.record("run-01", note="", snapshot=snapshot, reports={"valid": report([row("valid-01", 0.0)])},
                        gguf={"file": "outputs/x/x.gguf", "bytes": 1, "sha256": "0" * 64}, harness="h", ollama="v",
                        training=TRAINING)
        copied = json.loads((runs.RUNS_DIR / "run-01" / "data" / "train_questions.json").read_text(encoding="utf-8"))
        self.assertEqual(len(copied), len(questions))

    def test_index_table_counts_changes_and_marks_changed_sets(self):
        with quiet():
            self.record("run-00", [row("valid-01", 0.0)], note="학습 전 기본 모델")
            self.record("run-01", [row("valid-01", 100.0)], note="같은 문항 | 그대로")
            questions, answers = data.load_set("train")
            self.write("train_questions.json", questions[:-1])
            self.write("train_answers.json", answers[:-1])
            self.record("run-02", [row("valid-01", 100.0), row("valid-02", 50.0)], note="한 문항 뺌")
        table = (runs.RUNS_DIR / "README.md").read_text(encoding="utf-8")
        self.assertIn("| [run-00](run-00/README.md) | 학습 전 기본 모델 | - | - | - | - | - | 0.00 | 50.00 |", table)
        self.assertIn(f"| [run-01](run-01/README.md) | 같은 문항 \\| 그대로 | {len(questions)} | 없음 | 39 | 기본값 "
                      "| 0.1184 | 100.00 | 50.00 |", table)
        # 학습 문항 하나를 뺐고, valid 문항이 늘어 앞 run과 점수를 바로 비교할 수 없다.
        self.assertIn(f"| [run-02](run-02/README.md) | 한 문항 뺌 | {len(questions) - 1} | -1 | 39 | 기본값 "
                      "| 0.1184 | 75.00* | 50.00 |", table)
        self.assertIn("| run-02 | 75.00 | - | - | 50.00 | - | - |", table)


    def test_settings_cell_shows_values_that_differ_from_the_template(self):
        with quiet():
            self.record("run-01", [row("valid-01", 0.0)], training={**TRAINING, "epochs": 5, "learning_rate": 1e-4})
        table = (runs.RUNS_DIR / "README.md").read_text(encoding="utf-8")
        self.assertIn("| 39 | epochs 5, learning_rate 0.0001 | 0.1184 |", table)
        self.assertIn("기본값(epochs 3, learning_rate 0.0002, rank 16, max_length 1024)", table)
        self.assertEqual(runs.settings_cell(None), "-")


class CompareTests(RunsTestCase):
    def test_data_changes(self):
        old = ([{"id": "a", "question": "가"}, {"id": "b", "question": "나"}, {"id": "c", "question": "다"}],
               [{"id": "a"}, {"id": "b"}, {"id": "c"}])
        new = ([{"id": "a", "question": "가"}, {"id": "b", "question": "나!"}, {"id": "d", "question": "라"}],
               [{"id": "a"}, {"id": "b"}, {"id": "d"}])
        self.assertEqual(runs.data_changes(old, new), {"added": ["d"], "removed": ["c"], "changed": ["b"]})
        self.assertEqual(runs.change_cell(runs.data_changes(old, new)), "+1 -1 고침 1")
        self.assertEqual(runs.change_line("학습 문항", runs.data_changes(old, old)), "학습 문항: 바뀐 것 없음")
        self.assertEqual(runs.change_line("학습 문항", None), "학습 문항: 문항 파일을 읽지 못해 견주지 못했습니다")

    def compare(self, old_run: str, new_run: str) -> tuple[str, str]:
        """(터미널 출력, 비교 파일 내용)"""
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            runs.print_comparison(old_run, new_run)
        return output.getvalue(), (runs.COMPARE_DIR / f"{old_run}-{new_run}.md").read_text(encoding="utf-8")

    def test_comparison_shows_public_scores_and_writes_question_details(self):
        valid = [row("valid-01", 0.0)]
        with quiet():
            self.record("run-01", valid, [row("public-01", 0.0), row("public-02", 100.0), row("public-03", 100.0)])
            self.record("run-02", valid, [row("public-01", 100.0), row("public-02", 60.0), row("public-03", 100.0)])
        text, detail = self.compare("run-01", "run-02")
        self.assertIn("===== run-01 → run-02 =====", text)
        self.assertIn("학습 문항: 바뀐 것 없음", text)
        self.assertIn("학습 설정: 바뀐 것 없음", text)
        self.assertIn("public 66.67 → 86.67 (+20.00)  오름 1, 내림 1, 같음 1", text)
        self.assertIn("  fact 66.67 → 86.67, composite - → -, unknown - → -", text)
        self.assertIn("상세 비교: outputs/compare/run-01-run-02.md", text)
        self.assertNotIn("public-02", text)  # 문항별 내용은 터미널에 보이지 않고 파일에만 쓴다.
        self.assertNotIn("valid", text)  # valid는 train 출력과 실험 표에서 본다.
        self.assertNotIn("비교할 수 없습니다", text)
        self.assertTrue(detail.startswith("# run-01 → run-02 비교\n\n`uv run compare 1 2`이 쓴 파일이다."))
        self.assertIn("- public 66.67 → 86.67 (+20.00)  오름 1, 내림 1, 같음 1", detail)
        self.assertLess(detail.index("- `public-02` fact 100.00 → 60.00"), detail.index("- `public-01` fact 0.00 → 100.00"))
        self.assertIn("  - run-01 응답: `{", detail)
        self.assertEqual(detail.count(" 응답: "), 2)  # 내린 문항 하나만 두 run의 응답을 적는다.
        self.assertNotIn("valid", detail)

    def test_comparison_uses_only_questions_present_in_both_runs(self):
        valid = [row("valid-01", 0.0)]
        with quiet():
            self.record("run-01", valid, [row("public-01", 0.0), row("public-02", 100.0)])
            self.record("run-02", valid, [row("public-01", 100.0), row("public-02", 100.0, question="고친 질문"),
                                          row("public-03", 0.0)])
        text, detail = self.compare("run-01", "run-02")
        self.assertIn("오름 1, 내림 0, 같음 0, 한쪽에만 있거나 질문·정답이 바뀌어 뺀 문항 2", text)
        self.assertIn("  문항이 달라 평균을 바로 비교할 수 없습니다. 같은 문항 1개 평균: 0.00 → 100.00", text)
        self.assertIn("\n문항이 달라 평균을 바로 비교할 수 없습니다.", detail)


class MarkdownTests(unittest.TestCase):
    def test_settings_line(self):
        self.assertEqual(runs.settings_line(TRAINING, {**TRAINING, "epochs": 5, "rank": 8}),
                         "학습 설정: epochs 3 → 5, rank 16 → 8")
        self.assertIsNone(runs.settings_line(None, TRAINING))  # run-00은 학습하지 않은 기록이다.

    def test_code_survives_backticks(self):
        self.assertEqual(runs.code('{"a": 1}'), '`{"a": 1}`')
        self.assertEqual(runs.code("```json\n{}\n```"), "```` ```json {} ``` ````")

    def test_cell_keeps_the_table_intact(self):
        self.assertEqual(runs.cell("a | b\nc"), "a \\| b c")
        self.assertEqual(runs.cell(""), "-")


if __name__ == "__main__":
    unittest.main()
