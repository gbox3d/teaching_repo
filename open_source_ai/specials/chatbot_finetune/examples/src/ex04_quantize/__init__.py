"""선택: 이미 학습한 어댑터로 q8_0 모델을 하나 더 만든다. 다시 학습하지 않는다.
GGUF 파일이 작아진다. 답이 달라질 수 있으므로 ex03으로 같은 문항을 다시 잰다."""

from botkit.harness import harness_model
from botkit.training import OUTPUTS_DIR, build

QUANTIZATION = "q8_0"


def main() -> None:
    name = harness_model()
    adapter_dir = OUTPUTS_DIR / name / "adapter"
    if not (adapter_dir / "adapter_config.json").exists():
        raise SystemExit(f"저장한 어댑터가 없습니다: outputs/{name}/adapter. 먼저 uv run ex02로 학습하세요.")
    quantized = f"{name}-{QUANTIZATION.replace('_', '')}"
    build(quantized, adapter_dir, QUANTIZATION)
    print(f'다음: ex03의 COMPARE_WITH에 "{quantized}" 추가 → uv run ex03.')
