"""예제 명령이 하네스의 MODEL 한 곳에서 이름을 읽는지 확인한다. 학습과 평가는 실행하지 않는다."""

import tempfile
import unittest
from pathlib import Path
from unittest import mock

import ex02_train
import ex03_evaluate
import ex04_quantize


class ExampleWiringTests(unittest.TestCase):
    def test_ex02_trains_under_the_harness_model_name(self):
        with mock.patch.object(ex02_train, "harness_model", return_value="wku-lora-07"), \
                mock.patch.object(ex02_train, "train") as train:
            ex02_train.main()
        train.assert_called_once_with("wku-lora-07", epochs=ex02_train.EPOCHS,
                                      learning_rate=ex02_train.LEARNING_RATE)

    def test_ex03_compares_the_listed_models_and_the_harness_model(self):
        with mock.patch.object(ex03_evaluate, "harness_model", return_value="wku-lora-07"), \
                mock.patch.object(ex03_evaluate, "compare") as compare:
            ex03_evaluate.main()
        compare.assert_called_once_with([*ex03_evaluate.COMPARE_WITH, "wku-lora-07"], ex03_evaluate.QUESTION_SET)


class QuantizeTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.outputs = Path(folder.name)
        for patcher in (mock.patch.object(ex04_quantize, "OUTPUTS_DIR", self.outputs),
                        mock.patch.object(ex04_quantize, "harness_model", return_value="wku-lora-07")):
            patcher.start()
            self.addCleanup(patcher.stop)

    def test_ex04_needs_a_trained_adapter(self):
        with mock.patch.object(ex04_quantize, "build") as build, \
                self.assertRaisesRegex(SystemExit, "저장한 어댑터가 없습니다: outputs/wku-lora-07/adapter"):
            ex04_quantize.main()
        build.assert_not_called()

    def test_ex04_builds_a_second_model_from_the_same_adapter(self):
        adapter_dir = self.outputs / "wku-lora-07" / "adapter"
        adapter_dir.mkdir(parents=True)
        (adapter_dir / "adapter_config.json").write_text("{}", encoding="utf-8")
        with mock.patch.object(ex04_quantize, "build") as build, mock.patch("builtins.print"):
            ex04_quantize.main()
        quantization = ex04_quantize.QUANTIZATION
        build.assert_called_once_with(f"wku-lora-07-{quantization.replace('_', '')}", adapter_dir, quantization)


if __name__ == "__main__":
    unittest.main()
