"""명세(data/adapter_spec.json)대로 연습용 LoRA 어댑터 파일을 만든다. 표준 라이브러리만 쓴다.

만드는 것(폴더 given_adapter/):
  adapter_config.json        PEFT 어댑터 설정과 같은 꼴(r, lora_alpha, use_rslora, target_modules 등)
  adapter_model.safetensors  텐서마다 F32, 값은 모두 0. 7주차 학습 결과와 같은 이름·모양 규칙을 따른다
이 파일은 고치지 않는다.
"""

import json
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SPEC = ROOT / "data" / "adapter_spec.json"
OUT = ROOT / "given_adapter"


def tensor_shapes(spec):
    """(텐서 이름, 모양) 목록. 층마다 대상 모듈마다 lora_A(r, 입력)와 lora_B(출력, r)."""
    r = spec["r"]
    shapes = []
    for layer in spec["layers"]:
        for module in spec["target_modules"]:
            prefix = f"base_model.model.model.layers.{layer}.self_attn.{module}"
            shapes.append((prefix + ".lora_A.weight", [r, spec["in_features"][module]]))
            shapes.append((prefix + ".lora_B.weight", [spec["out_features"][module], r]))
    return sorted(shapes)


def write_safetensors(path, shapes):
    """safetensors 꼴: 앞 8바이트(헤더 길이, little-endian) + JSON 헤더 + 텐서 데이터."""
    header = {"__metadata__": {"format": "pt"}}
    offset = 0
    for name, shape in shapes:
        size = 4
        for dim in shape:
            size *= dim
        header[name] = {"dtype": "F32", "shape": shape, "data_offsets": [offset, offset + size]}
        offset += size
    data = json.dumps(header, separators=(",", ":")).encode("utf-8")
    data += b" " * (-len(data) % 8)
    with path.open("wb") as f:
        f.write(struct.pack("<Q", len(data)))
        f.write(data)
        block = bytes(1 << 20)
        left = offset
        while left > 0:
            step = min(left, len(block))
            f.write(block[:step])
            left -= step


def main():
    spec = json.loads(SPEC.read_text(encoding="utf-8"))
    OUT.mkdir(exist_ok=True)
    config = {
        "base_model_name_or_path": spec["base_model_name_or_path"],
        "peft_type": "LORA",
        "task_type": "CAUSAL_LM",
        "r": spec["r"],
        "lora_alpha": spec["lora_alpha"],
        "use_rslora": spec["use_rslora"],
        "target_modules": spec["target_modules"],
        "layers_to_transform": spec["layers"],
        "lora_dropout": 0.0,
        "bias": "none",
    }
    (OUT / "adapter_config.json").write_text(json.dumps(config, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    model = OUT / "adapter_model.safetensors"
    write_safetensors(model, tensor_shapes(spec))
    print(f"만들었습니다: given_adapter/adapter_config.json, given_adapter/adapter_model.safetensors ({model.stat().st_size}바이트)")
