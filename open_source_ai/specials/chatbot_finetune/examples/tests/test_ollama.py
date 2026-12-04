"""botkit.ollama의 조회 함수를 확인한다. 실제 Ollama를 부르지 않는다."""

import unittest
from unittest import mock

from botkit import ollama

TAGS = {"models": [{"name": "wku-base:latest", "digest": "f5a93861a550" + "0" * 52},
                   {"name": "qwen3.5:2b", "digest": "0689d44085e0" + "0" * 52}]}


class OllamaTests(unittest.TestCase):
    def test_registered_models_maps_name_to_short_id(self):
        with mock.patch.object(ollama, "fetch", return_value=TAGS):
            self.assertEqual(ollama.registered_models(),
                             {"wku-base:latest": "f5a93861a550", "qwen3.5:2b": "0689d44085e0"})

    def test_tagged_adds_latest_only_when_missing(self):
        self.assertEqual(ollama.tagged("wku-base"), "wku-base:latest")
        self.assertEqual(ollama.tagged("qwen3.5:2b"), "qwen3.5:2b")
        # 제출용으로 올린 모델의 이름. Ollama는 태그 없이 받으면 latest를 붙여 둔다.
        self.assertEqual(ollama.tagged("someone/wku-lora-03"), "someone/wku-lora-03:latest")
        self.assertEqual(ollama.tagged("hf.co/someone/wku-lora-03"), "hf.co/someone/wku-lora-03:latest")

    def test_loaded_models_lists_names(self):
        with mock.patch.object(ollama, "fetch", return_value={"models": [{"name": "wku-base:latest"}]}):
            self.assertEqual(ollama.loaded_models(), ["wku-base:latest"])

    def test_unload_waits_until_the_models_are_gone(self):
        states = iter([["a:latest", "b:latest"], ["b:latest"], []])
        with mock.patch.object(ollama, "loaded_models", side_effect=lambda: next(states)), \
                mock.patch.object(ollama.subprocess, "run") as run, \
                mock.patch.object(ollama.time, "sleep") as sleep:
            self.assertEqual(ollama.unload_models(), ["a:latest", "b:latest"])
        self.assertEqual([call.args[0] for call in run.call_args_list],
                         [["ollama", "stop", "a:latest"], ["ollama", "stop", "b:latest"]])
        self.assertEqual(run.call_args.kwargs["env"]["OLLAMA_HOST"], ollama.OLLAMA_HOST)
        sleep.assert_called_once_with(0.5)

    def test_unload_does_nothing_when_no_model_is_loaded(self):
        with mock.patch.object(ollama, "loaded_models", return_value=[]), \
                mock.patch.object(ollama.subprocess, "run") as run:
            self.assertEqual(ollama.unload_models(), [])
        run.assert_not_called()

    def test_unload_stops_when_a_model_stays_loaded(self):
        with mock.patch.object(ollama, "loaded_models", return_value=["a:latest"]), \
                mock.patch.object(ollama.subprocess, "run"), \
                mock.patch.object(ollama, "UNLOAD_WAIT", -1.0), \
                self.assertRaisesRegex(SystemExit, "Ollama가 모델을 내리지 못했습니다: a:latest"):
            ollama.unload_models()

    def test_server_down_stops_with_guidance(self):
        with mock.patch.object(ollama, "fetch", side_effect=OSError("연결 거부")), \
                self.assertRaisesRegex(SystemExit, "Ollama에 연결하지 못했습니다"):
            ollama.registered_models()

    def test_require_ollama_needs_the_command_and_the_server(self):
        with mock.patch.object(ollama.shutil, "which", return_value=None), \
                self.assertRaisesRegex(SystemExit, "ollama 명령을 찾지 못했습니다"):
            ollama.require_ollama()
        with mock.patch.object(ollama.shutil, "which", return_value="ollama"), \
                mock.patch.object(ollama, "fetch", return_value=TAGS):
            self.assertIn("wku-base:latest", ollama.require_ollama())


if __name__ == "__main__":
    unittest.main()
