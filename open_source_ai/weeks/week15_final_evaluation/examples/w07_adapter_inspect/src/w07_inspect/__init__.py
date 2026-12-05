"""LoRA 어댑터 파일(given_adapter/)의 헤더를 읽어 텐서 수·원소 수·r·scale을 출력한다.

torch 없이 표준 라이브러리만 쓴다. 어댑터는 먼저 `uv run make-adapter`로 만든다.
"""

import json
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ADAPTER_DIR = ROOT / "given_adapter"


def read_header(path):
    """safetensors 파일의 헤더를 dict로 돌려준다.

    파일 앞 8바이트는 헤더 길이(little-endian 정수)이고, 그 뒤가 JSON 헤더다.
    헤더의 키는 텐서 이름이고 값은 {"dtype", "shape", "data_offsets"}다.
    텐서가 아닌 "__metadata__" 항목이 하나 함께 들어 있다.
    """
    with open(path, "rb") as f:
        (length,) = struct.unpack("<Q", f.read(8))
        return json.loads(f.read(length).decode("utf-8"))


def load_config(folder):
    """어댑터 폴더의 adapter_config.json을 dict로 돌려준다(r, lora_alpha, use_rslora, target_modules 등)."""
    return json.loads((Path(folder) / "adapter_config.json").read_text(encoding="utf-8"))


def summarize(header, config):
    """헤더와 설정에서 어댑터 요약을 만든다.

    돌려주는 값: dict
      "tensors"  — 텐서 수(정수)
      "elements" — 모든 텐서의 원소 수 합(정수). 원소 수는 모양(shape)의 곱이다
      "groups"   — 묶는 단위(문제의 값 표)별 원소 수 합 dict
      "r"        — lora_A 텐서에서 읽은 r(정수)
      "scale"    — 문제의 값 표의 식으로 계산한 scale(실수)
    """
    raise NotImplementedError("summarize를 채운다")


def main():
    model = ADAPTER_DIR / "adapter_model.safetensors"
    if not model.exists():
        print("given_adapter/에 어댑터가 없습니다. 먼저 uv run make-adapter를 실행하세요.")
        raise SystemExit(1)
    result = summarize(read_header(model), load_config(ADAPTER_DIR))
    print(f"어댑터 폴더: {ADAPTER_DIR.name}")
    print(f"텐서 수: {result['tensors']}")
    print(f"원소 수: {result['elements']}")
    print(f"r: {result['r']}")
    print(f"scale: {result['scale']}")
    for key in sorted(result["groups"]):
        print(f"묶음 {key}: {result['groups'][key]}")
