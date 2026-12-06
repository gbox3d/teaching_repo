"""botkit.training에서 GPU 없이 확인할 수 있는 부분: 조건 검사, 토큰 labels, 외부 도구 호출 모양.
실제 학습·변환·등록은 기준 PC에서 따로 확인한다."""

import contextlib
import hashlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from botkit import training


class StubTokenizer:
    """메시지마다 [역할 표시] + 글자 토큰 + [끝 표시]를 내는 가짜 토크나이저."""
    ROLES = {"system": 101, "user": 102, "assistant": 103}
    END = 2

    def apply_chat_template(self, messages, add_generation_prompt=False):
        ids = []
        for message in messages:
            ids += [self.ROLES[message["role"]]] + [ord(char) % 50 + 10 for char in message["content"]] + [self.END]
        if add_generation_prompt:
            ids.append(self.ROLES["assistant"])
        return ids


ROW = {"messages": [{"role": "system", "content": "지시"}, {"role": "user", "content": "질문입니다"},
                    {"role": "assistant", "content": "정답"}]}


def quiet():
    return contextlib.redirect_stdout(io.StringIO())


class TokenizeTests(unittest.TestCase):
    def test_only_assistant_tokens_are_labels(self):
        with quiet():
            example = training.tokenize([ROW], StubTokenizer(), max_length=64)[0]
        prompt_length = len(StubTokenizer().apply_chat_template(ROW["messages"][:-1], add_generation_prompt=True))
        self.assertEqual(len(example["labels"]), len(example["input_ids"]))
        self.assertEqual(example["attention_mask"], [1] * len(example["input_ids"]))
        self.assertEqual(example["labels"][:prompt_length], [-100] * prompt_length)
        # 정답 글자 두 개와 끝 표시만 loss 계산에 들어간다.
        self.assertEqual(example["labels"][prompt_length:], example["input_ids"][prompt_length:])
        self.assertEqual(len(example["labels"][prompt_length:]), len("정답") + 1)

    def test_too_long_example_stops(self):
        with quiet(), self.assertRaisesRegex(SystemExit, "한도보다 긴 학습 예시"):
            training.tokenize([ROW], StubTokenizer(), max_length=5)


class TrainGuardTests(unittest.TestCase):
    """require_ready()가 무거운 모듈을 읽기 전에 멈추는 조건과, 학습·변환·등록의 순서."""

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)
        for name in ("OUTPUTS_DIR", "BASE_DIR", "CONVERTER_DIR"):
            patcher = mock.patch.object(training, name, self.folder / name.lower())
            patcher.start()
            self.addCleanup(patcher.stop)

    def prepared(self) -> None:
        """기본 모델과 변환기가 있는 것처럼 꾸민다."""
        training.BASE_DIR.mkdir(parents=True)
        (training.BASE_DIR / "model.safetensors").write_bytes(b"")
        training.CONVERTER_DIR.mkdir(parents=True)
        (training.CONVERTER_DIR / "convert_hf_to_gguf.py").write_text("", encoding="utf-8")

    def test_bad_name(self):
        for name in ("Wku Lora", "wku/lora", "-wku", ""):
            with self.subTest(name=name), self.assertRaisesRegex(SystemExit, "이름은 영문 소문자"):
                training.require_ready(name)

    def test_missing_base_model_or_converter(self):
        with self.assertRaisesRegex(SystemExit, "먼저 uv run prepare"):
            training.require_ready("wku-run-01")

    def test_interrupted_download_counts_as_missing(self):
        """prepare가 끊기면 config.json만 있고 가중치 파일은 없을 수 있다."""
        self.prepared()
        (training.BASE_DIR / "model.safetensors").unlink()
        (training.BASE_DIR / "config.json").write_text("{}", encoding="utf-8")
        with self.assertRaisesRegex(SystemExit, "먼저 uv run prepare"):
            training.require_ready("wku-run-01")

    def test_name_left_by_an_unrecorded_run_does_not_stop(self):
        """기록 전에 끊긴 run의 모델이 Ollama에 남아 있으면 다음 학습이 같은 이름으로 바꿔 등록한다."""
        self.prepared()
        with mock.patch.object(training, "require_ollama", return_value={"wku-run-01:latest": "f" * 12}):
            training.require_ready("wku-run-01")

    def test_ollama_problem_stops_before_training(self):
        self.prepared()
        with mock.patch.object(training, "require_ollama", side_effect=SystemExit("Ollama에 연결하지 못했습니다")), \
                self.assertRaisesRegex(SystemExit, "Ollama에 연결하지 못했습니다"):
            training.require_ready("wku-run-01")

    def test_low_disk_space_stops_before_training(self):
        self.prepared()
        usage = mock.Mock(free=10**9)
        with mock.patch.object(training, "require_ollama", return_value={}), \
                mock.patch.object(training.shutil, "disk_usage", return_value=usage), \
                self.assertRaisesRegex(SystemExit, "디스크 여유 공간이 4GB보다 적습니다"):
            training.require_ready("wku-run-01")

    def test_train_returns_what_the_run_record_needs(self):
        stats = {"device": "cuda", "steps": 30, "loss": 0.12}

        def fake_build(name, adapter_dir):
            gguf = training.OUTPUTS_DIR / name / f"{name}.gguf"
            gguf.write_bytes(b"gguf")
            return gguf

        rows = [ROW] * 5
        settings = {"epochs": 5, "learning_rate": 1e-4, "rank": 8, "max_length": 2048}
        with mock.patch.object(training, "ROOT", self.folder), \
                mock.patch.object(training, "unload_models", return_value=[]), \
                mock.patch.object(training, "fit", return_value=stats) as fit, \
                mock.patch.object(training, "build", side_effect=fake_build), quiet():
            result = training.train("wku-run-01", rows, settings)
        run_dir = training.OUTPUTS_DIR / "wku-run-01"
        fit.assert_called_once_with(rows, run_dir / "adapter", 5, 1e-4, 8, 2048)
        self.assertEqual(len((run_dir / "train.jsonl").read_text(encoding="utf-8").splitlines()), 5)
        self.assertEqual(result["gguf"], {"file": "outputs_dir/wku-run-01/wku-run-01.gguf", "bytes": 4,
                                          "sha256": hashlib.sha256(b"gguf").hexdigest()})
        self.assertEqual((result["examples"], result["steps"], result["loss"]), (5, 30, 0.12))
        self.assertEqual({key: result[key] for key in settings}, settings)

    def test_data_errors_stop_before_training(self):
        with mock.patch.object(training, "check", return_value=(["[train-01] 오류"], [])), quiet(), \
                self.assertRaisesRegex(SystemExit, "오류를 고친 뒤 다시 실행하세요"):
            training.training_rows()

    def test_training_rows_come_from_shipped_data(self):
        with quiet():
            rows, skipped = training.training_rows()
        self.assertGreater(len(rows), 0)
        self.assertEqual(rows[0]["messages"][-1]["role"], "assistant")
        self.assertTrue(all("검색 결과에" in line for line in skipped))

    def test_merged_folder_is_removed_even_when_conversion_fails(self):
        def fake_merge(adapter_dir, merged_dir):
            merged_dir.mkdir(parents=True)
            (merged_dir / "model.safetensors").write_bytes(b"big")

        with mock.patch.object(training, "merge", side_effect=fake_merge), \
                mock.patch.object(training, "convert", side_effect=SystemExit("실패한 명령")), \
                mock.patch.object(training, "register") as register, quiet(), \
                self.assertRaisesRegex(SystemExit, "실패한 명령"):
            training.build("wku-run-01", self.folder / "adapter")
        self.assertFalse((training.OUTPUTS_DIR / "wku-run-01" / "merged").exists())
        register.assert_not_called()

    def test_build_converts_registers_and_cleans_up(self):
        def fake_merge(adapter_dir, merged_dir):
            merged_dir.mkdir(parents=True)

        def fake_convert(merged_dir, gguf, outtype):
            gguf.write_bytes(b"gguf")

        with mock.patch.object(training, "merge", side_effect=fake_merge), \
                mock.patch.object(training, "convert", side_effect=fake_convert) as convert, \
                mock.patch.object(training, "register") as register, quiet():
            gguf = training.build("wku-run-01", self.folder / "adapter")
        run_dir = training.OUTPUTS_DIR / "wku-run-01"
        self.assertEqual(gguf, run_dir / "wku-run-01.gguf")
        self.assertEqual(convert.call_args.args[2], "f16")
        register.assert_called_once_with("wku-run-01", gguf)
        self.assertFalse((run_dir / "merged").exists())


class SettingsTests(unittest.TestCase):
    """training.toml 읽기. 학생이 고치는 파일이라 틀린 값은 학습 전에 고칠 곳을 알리고 멈춘다."""

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.file = Path(folder.name) / "training.toml"
        patcher = mock.patch.object(training, "SETTINGS_FILE", self.file)
        patcher.start()
        self.addCleanup(patcher.stop)

    def load(self, text: str) -> dict:
        self.file.write_text(text, encoding="utf-8")
        return training.load_settings()

    def test_shipped_file_has_the_four_settings(self):
        with mock.patch.object(training, "SETTINGS_FILE", training.ROOT / "training.toml"):
            self.assertEqual(list(training.load_settings()), list(training.DEFAULT_SETTINGS))

    def test_values_are_read_in_order(self):
        settings = self.load("max_length = 2048\nrank = 8\nlearning_rate = 1e-4\nepochs = 5\n")
        self.assertEqual(settings, {"epochs": 5, "learning_rate": 1e-4, "rank": 8, "max_length": 2048})
        self.assertEqual(training.settings_text(settings), "epochs 5, learning_rate 0.0001, rank 8, max_length 2048")

    def test_missing_file_stops(self):
        with self.assertRaisesRegex(SystemExit, "학습 설정 파일 training.toml이 없습니다"):
            training.load_settings()

    def test_syntax_error_stops(self):
        with self.assertRaisesRegex(SystemExit, "training.toml을 읽지 못했습니다"):
            self.load("epochs: 3\n")

    def test_typo_and_missing_names_stop(self):
        with self.assertRaisesRegex(SystemExit, "빠진 값: epochs, 모르는 값: epoch"):
            self.load("epoch = 5\nlearning_rate = 2e-4\nrank = 16\nmax_length = 1024\n")

    def test_bad_values_stop(self):
        rest = "learning_rate = 2e-4\nrank = 16\nmax_length = 1024\n"
        for value, message in (("0", "epochs는 1 이상의 정수"), ("2.5", "epochs는 1 이상의 정수"),
                               ("true", "epochs는 1 이상의 정수"), ('"3"', "epochs는 1 이상의 정수")):
            with self.subTest(value=value), self.assertRaisesRegex(SystemExit, message):
                self.load(f"epochs = {value}\n{rest}")
        with self.assertRaisesRegex(SystemExit, "learning_rate는 0보다 큰 수"):
            self.load("epochs = 3\nlearning_rate = -1e-4\nrank = 16\nmax_length = 1024\n")


class PrepareTests(unittest.TestCase):
    def test_interrupted_base_model_download_stops_before_conversion(self):
        """받다 끊긴 뒤 Hub에 연결되지 않으면 snapshot_download는 오류 없이 돌아온다. 가중치 없는 모델을 변환하지 않는다."""
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        base = Path(folder.name) / "base"
        with mock.patch.object(training, "BASE_DIR", base), \
                mock.patch.object(training, "require_ollama", return_value={}), \
                mock.patch("huggingface_hub.snapshot_download") as download, \
                mock.patch.object(training, "fetch_converter") as fetch_converter, \
                mock.patch.object(training, "convert") as convert, quiet(), \
                self.assertRaisesRegex(SystemExit, "기본 모델을 다 받지 못했습니다"):
            training.prepare_base()
        download.assert_called_once()
        fetch_converter.assert_not_called()
        convert.assert_not_called()


class ToolTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)

    def test_run_tool_returns_output(self):
        self.assertEqual(training.run_tool([sys.executable, "-c", "print('가나다')"]).strip(), "가나다")

    def test_run_tool_failure_shows_output_and_stops(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output), self.assertRaisesRegex(SystemExit, "실패한 명령"):
            training.run_tool([sys.executable, "-c", "import sys; print('무엇이 틀렸는지'); sys.exit(3)"])
        self.assertIn("무엇이 틀렸는지", output.getvalue())

    def test_run_tool_missing_program(self):
        with self.assertRaisesRegex(SystemExit, "명령을 찾지 못했습니다"):
            training.run_tool(["no-such-program-for-this-test"])

    def test_tools_talk_to_the_same_ollama_server_as_the_harness(self):
        code = "import os; print(os.environ['OLLAMA_HOST'])"
        self.assertEqual(training.run_tool([sys.executable, "-c", code]).strip(), "http://127.0.0.1:11434")

    def test_file_sha256(self):
        path = self.folder / "model.gguf"
        path.write_bytes(b"gguf")
        self.assertEqual(training.file_sha256(path), hashlib.sha256(b"gguf").hexdigest())

    def test_saved_adapter_names_the_base_model_instead_of_a_local_folder(self):
        """어댑터 폴더를 제출하거나 옮겨도 이 PC의 폴더 경로(계정 이름)가 따라가지 않게 한다."""
        local = "E:/student/kit/models/Qwen2.5-0.5B-Instruct"
        (self.folder / "adapter_config.json").write_text(
            json.dumps({"base_model_name_or_path": local, "revision": None, "r": 16}), encoding="utf-8")
        (self.folder / "README.md").write_text(f"base_model: {local}", encoding="utf-8")
        training.label_adapter(self.folder)
        config = json.loads((self.folder / "adapter_config.json").read_text(encoding="utf-8"))
        self.assertEqual(config, {"base_model_name_or_path": training.MODEL_ID, "revision": training.REVISION, "r": 16})
        self.assertFalse((self.folder / "README.md").exists())

    def test_register_writes_modelfile_next_to_gguf(self):
        gguf = self.folder / "wku-run-01.gguf"
        gguf.write_bytes(b"gguf")
        with mock.patch.object(training, "run_tool") as run_tool:
            training.register("wku-run-01", gguf)
        self.assertEqual((self.folder / "Modelfile").read_text(encoding="utf-8"),
                         "FROM ./wku-run-01.gguf\nPARAMETER temperature 0\n")
        run_tool.assert_called_once_with(["ollama", "create", "wku-run-01", "-f", "Modelfile"], cwd=self.folder)

    def test_convert_writes_partial_file_then_renames(self):
        gguf = self.folder / "model.gguf"

        def fake_converter(command, cwd=None):
            self.assertEqual(command[0], sys.executable)
            self.assertEqual(command[-2:], ["--outtype", "q8_0"])
            Path(command[command.index("--outfile") + 1]).write_bytes(b"gguf")
            return ""

        with mock.patch.object(training, "run_tool", side_effect=fake_converter):
            training.convert(self.folder / "merged", gguf, "q8_0")
        self.assertEqual(gguf.read_bytes(), b"gguf")
        self.assertFalse((self.folder / "model.gguf.part").exists())

    def test_failed_conversion_leaves_no_partial_file(self):
        gguf = self.folder / "model.gguf"

        def broken_converter(command, cwd=None):
            Path(command[command.index("--outfile") + 1]).write_bytes(b"half")
            raise SystemExit("실패한 명령")

        with mock.patch.object(training, "run_tool", side_effect=broken_converter), \
                self.assertRaisesRegex(SystemExit, "실패한 명령"):
            training.convert(self.folder / "merged", gguf, "f16")
        self.assertEqual(list(self.folder.iterdir()), [])

    def test_converter_folder_without_git_is_never_touched(self):
        """.git이 없는 폴더에 git -C를 쓰면 바깥 저장소가 바뀐다. 아무 명령도 실행하지 않고 멈춰야 한다."""
        broken = self.folder / "llama.cpp"
        broken.mkdir()
        with mock.patch.object(training, "CONVERTER_DIR", broken), \
                mock.patch.object(training, "run_tool") as run_tool, \
                mock.patch.object(training, "converter_commit") as converter_commit, \
                self.assertRaisesRegex(SystemExit, "Remove-Item -Recurse -Force tools/llama.cpp"):
            training.fetch_converter()
        run_tool.assert_not_called()
        converter_commit.assert_not_called()

    def test_ready_converter_is_not_fetched_again(self):
        ready = self.folder / "llama.cpp"
        (ready / ".git").mkdir(parents=True)
        (ready / ".git" / "HEAD").write_text("ref: refs/heads/master\n", encoding="utf-8")
        (ready / "convert_hf_to_gguf.py").write_text("", encoding="utf-8")
        with mock.patch.object(training, "CONVERTER_DIR", ready), \
                mock.patch.object(training, "converter_commit", return_value=training.CONVERTER_COMMIT), \
                mock.patch.object(training, "run_tool") as run_tool:
            training.fetch_converter()
        run_tool.assert_not_called()

    def test_half_cloned_converter_is_repaired_or_reported(self):
        """받다 끊긴 폴더는 HEAD를 읽지 못한다. 다시 받아 보고, 그래도 안 되면 지우라고 안내한다."""
        half = self.folder / "llama.cpp"
        (half / ".git").mkdir(parents=True)
        (half / ".git" / "HEAD").write_text("ref: refs/heads/master\n", encoding="utf-8")
        with mock.patch.object(training, "CONVERTER_DIR", half), \
                mock.patch.object(training, "converter_commit", return_value=""), \
                mock.patch.object(training, "run_tool") as run_tool, \
                self.assertRaisesRegex(SystemExit, "맞추지 못했습니다"):
            training.fetch_converter()
        commands = [call.args[0] for call in run_tool.call_args_list]
        self.assertEqual([command[5] for command in commands], ["sparse-checkout", "fetch", "checkout"])
        # 저장소 위치를 직접 준다. .git이 망가져도 git이 바깥 저장소로 올라가지 않는다.
        expected = ["git", "--git-dir", str(half / ".git"), "--work-tree", str(half)]
        self.assertTrue(all(command[:5] == expected for command in commands))

    def test_git_folder_without_head_is_reported_before_running_git(self):
        """지우다 만 폴더에는 .git 안에 pack 파일만 남는다. git을 부르기 전에 지우라고 안내한다."""
        broken = self.folder / "llama.cpp"
        (broken / ".git" / "objects" / "pack").mkdir(parents=True)
        with mock.patch.object(training, "CONVERTER_DIR", broken), \
                mock.patch.object(training, "run_tool") as run_tool, \
                self.assertRaisesRegex(SystemExit, "받다 만 상태입니다"):
            training.fetch_converter()
        run_tool.assert_not_called()

    def test_missing_git_does_not_crash_when_reading_the_commit(self):
        with mock.patch.object(training.subprocess, "run", side_effect=FileNotFoundError("git")):
            self.assertEqual(training.converter_commit(), "")

    def test_broken_converter_git_never_reaches_the_outer_repository(self):
        """.git 폴더가 있어도 저장소가 아니면 git -C는 위로 올라간다. --git-dir는 거기서 멈춘다."""
        broken = self.folder / "llama.cpp"
        (broken / ".git" / "objects" / "pack").mkdir(parents=True)
        with mock.patch.object(training, "CONVERTER_DIR", broken):
            self.assertEqual(training.converter_commit(), "")
            self.assertEqual(training.converter_git()[1:3], ["--git-dir", str(broken / ".git")])


if __name__ == "__main__":
    unittest.main()
