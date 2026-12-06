"""기본 모델 준비(prepare_base)와 학습 → 병합 → GGUF 변환 → Ollama 등록(train).
7주차의 LoRA 학습·병합과 GGUF 변환·등록 절차를 함수로 묶었다. 명령의 순서와 출력은 botkit.commands에 있다.
torch·transformers·peft는 쓰는 함수 안에서 불러온다. 조건이 맞지 않으면 무거운 모듈을 읽기 전에 멈춘다."""

import gc
import hashlib
import json
import math
import os
import re
import shutil
import subprocess
import sys
import time
import tomllib
from pathlib import Path

from botkit.data import ROOT, check, load_set, sft_rows
from botkit.ollama import OLLAMA_HOST, require_ollama, unload_models

# 학습 설정은 과제 틀 루트의 training.toml에 있다. 학생이 고칠 수 있고, 쓴 값은 run 기록에 남는다.
SETTINGS_FILE = ROOT / "training.toml"
# 과제 틀이 배포하는 training.toml의 값. 실험 표는 이 값과 다른 설정만 적는다. training.toml과 같게 둔다.
DEFAULT_SETTINGS = {"epochs": 3, "learning_rate": 2e-4, "rank": 16, "max_length": 1024}

MODEL_ID = "Qwen/Qwen2.5-0.5B-Instruct"
REVISION = "7ae557604adf67be50417f59c2c2f167def9a775"  # 같은 파일을 받도록 Hugging Face commit을 고정한다.
BASE_DIR = ROOT / "models" / "Qwen2.5-0.5B-Instruct"  # prepare가 받는 기본 모델. 학습·병합·변환이 함께 쓴다.
BASE_NAME = "wku-base"  # 학습 전 모델을 Ollama에 등록하는 이름
OUTPUTS_DIR = ROOT / "outputs"  # 모델 이름마다 폴더 하나: 학습 예시, 어댑터, GGUF, Modelfile
CONVERTER_DIR = ROOT / "tools" / "llama.cpp"
CONVERTER_URL = "https://github.com/ggml-org/llama.cpp.git"
CONVERTER_COMMIT = "ccd360f060a0f17b87ee0d4c5d91ee84cfdff484"  # 7주차와 같은 변환기
SEED = 42
TARGETS = ["q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj"]
ACCUMULATION = 4  # 학습 예시 4건마다 가중치를 한 번 고친다(1 step).
NAME_PATTERN = re.compile(r"[a-z0-9][a-z0-9._-]*")
FREE_SPACE = 4 * 10**9  # 실행 중에 병합 폴더(약 2GB)와 GGUF(약 1GB)가 함께 있다.
# 변환기 폴더에는 읽기 전용 파일이 있어 -Force 없이 지우면 일부가 남는다.
REMOVE_CONVERTER = "Remove-Item -Recurse -Force tools/llama.cpp 명령으로 폴더를 지우고 uv run prepare를 다시 실행하세요."


def load_settings() -> dict:
    """training.toml의 학습 설정을 읽고 검사한다. 틀리면 고칠 곳을 알리고 멈춘다."""
    name = SETTINGS_FILE.name
    try:
        with SETTINGS_FILE.open("rb") as file:
            settings = tomllib.load(file)
    except FileNotFoundError:
        raise SystemExit(f"학습 설정 파일 {name}이 없습니다. 과제 틀의 {name}을 다시 복사하세요.") from None
    except tomllib.TOMLDecodeError as exc:
        raise SystemExit(f"{name}을 읽지 못했습니다. 한 줄에 이름 = 값 하나씩 적었는지 확인하세요. {exc}") from None
    missing = [key for key in DEFAULT_SETTINGS if key not in settings]
    unknown = [key for key in settings if key not in DEFAULT_SETTINGS]
    if missing or unknown:
        raise SystemExit(f"{name}에는 {', '.join(DEFAULT_SETTINGS)} 네 값을 적어야 합니다. "
                         f"빠진 값: {', '.join(missing) or '없음'}, 모르는 값: {', '.join(unknown) or '없음'}")
    for key, value in settings.items():
        kinds = (int, float) if key == "learning_rate" else (int,)
        if isinstance(value, bool) or not isinstance(value, kinds) or value <= 0:
            kind = "0보다 큰 수" if key == "learning_rate" else "1 이상의 정수"
            raise SystemExit(f"{name}의 {key}는 {kind}여야 합니다: {value!r}")
    return {key: settings[key] for key in DEFAULT_SETTINGS}


def settings_text(settings: dict) -> str:
    """예: epochs 3, learning_rate 0.0002, rank 16, max_length 1024"""
    return ", ".join(f"{key} {value:g}" for key, value in settings.items())


def run_tool(command: list[str], cwd: Path | None = None) -> str:
    """외부 도구(git, ollama, 변환기)를 실행한다. 실패하면 도구가 남긴 마지막 출력을 보여 주고 멈춘다."""
    env = os.environ.copy()
    # ollama 명령도 하네스와 같은 서버를 보게 한다.
    env.update(PYTHONIOENCODING="utf-8", PYTHONUTF8="1", OLLAMA_HOST=OLLAMA_HOST)
    try:
        result = subprocess.run(command, cwd=cwd, env=env, capture_output=True,
                                text=True, encoding="utf-8", errors="replace")
    except FileNotFoundError:
        raise SystemExit(f"{command[0]} 명령을 찾지 못했습니다. 설치했는지, 새 터미널에서 실행되는지 확인하세요.") from None
    if result.returncode != 0:
        print((result.stdout + result.stderr)[-3000:])
        raise SystemExit(f"실패한 명령: {' '.join(command)}")
    return result.stdout


def converter_git() -> list[str]:
    """변환기 폴더의 git 명령. 저장소 위치를 직접 준다.
    git -C를 쓰면 .git이 망가진 폴더에서 git이 위로 올라가 바깥 저장소(이 강의 저장소)를 건드린다."""
    return ["git", "--git-dir", str(CONVERTER_DIR / ".git"), "--work-tree", str(CONVERTER_DIR)]


def converter_commit() -> str:
    """변환기 폴더가 가리키는 commit. 받다 만 폴더라 읽지 못하면 빈 문자열이다."""
    try:
        result = subprocess.run(converter_git() + ["rev-parse", "HEAD"], capture_output=True, text=True)
    except FileNotFoundError:
        return ""  # git이 없으면 다음 git 명령에서 run_tool이 설치를 안내한다.
    return result.stdout.strip() if result.returncode == 0 else ""


def fetch_converter() -> None:
    """llama.cpp에서 GGUF 변환에 필요한 폴더만 고정한 commit으로 받는다."""
    script = CONVERTER_DIR / "convert_hf_to_gguf.py"
    if CONVERTER_DIR.exists() and not (CONVERTER_DIR / ".git" / "HEAD").exists():
        raise SystemExit(f"{CONVERTER_DIR} 폴더가 있지만 받다 만 상태입니다. {REMOVE_CONVERTER}")
    if not CONVERTER_DIR.exists():
        # 저장소 전체를 받으면 경로가 길어 Windows의 260자 제한에 걸릴 수 있다. 필요한 두 폴더만 받는다.
        run_tool(["git", "clone", "--depth", "1", "--filter=blob:none", "--sparse",
                  CONVERTER_URL, str(CONVERTER_DIR)])
    if converter_commit() != CONVERTER_COMMIT or not script.exists():
        git = converter_git()
        run_tool(git + ["sparse-checkout", "set", "gguf-py", "conversion"])
        run_tool(git + ["fetch", "--depth", "1", "origin", CONVERTER_COMMIT])
        run_tool(git + ["checkout", CONVERTER_COMMIT])
    if converter_commit() != CONVERTER_COMMIT or not script.exists():
        raise SystemExit(f"변환기를 {CONVERTER_COMMIT[:7]}로 맞추지 못했습니다. {REMOVE_CONVERTER}")


def convert(model_dir: Path, gguf: Path, outtype: str) -> None:
    """Hugging Face 형식의 모델 폴더를 GGUF 파일 하나로 바꾼다. outtype은 f16 또는 q8_0이다."""
    partial = gguf.with_name(gguf.name + ".part")  # 중간에 끊긴 파일을 완성본으로 잘못 쓰지 않게 한다.
    try:
        run_tool([sys.executable, str(CONVERTER_DIR / "convert_hf_to_gguf.py"), str(model_dir),
                  "--outfile", str(partial), "--outtype", outtype])
        partial.replace(gguf)
    finally:
        partial.unlink(missing_ok=True)


def register(name: str, gguf: Path) -> None:
    """GGUF 파일을 Ollama에 name으로 등록한다. 같은 이름이 이미 있으면 새 파일로 바뀐다."""
    # SYSTEM은 넣지 않는다. 시스템 지시는 하네스가 요청마다 보낸다.
    (gguf.parent / "Modelfile").write_text(f"FROM ./{gguf.name}\nPARAMETER temperature 0\n", encoding="utf-8")
    run_tool(["ollama", "create", name, "-f", "Modelfile"], cwd=gguf.parent)


def file_sha256(path: Path) -> str:
    """파일 내용의 sha256. 제출한 파일과 잰 파일이 같은지 대조할 때 쓴다."""
    digest = hashlib.sha256()
    with path.open("rb") as file:
        while chunk := file.read(2**20):
            digest.update(chunk)
    return digest.hexdigest()


def prepare_base() -> Path:
    """uv run prepare의 [1/4]~[3/4]. 기본 모델과 변환기를 받고 학습 전 모델을 등록한다. 그 GGUF 경로를 돌려준다.
    끝난 단계는 건너뛰므로 중간에 끊겨도 다시 실행하면 이어진다."""
    require_ollama()
    from huggingface_hub import snapshot_download

    print(f"[1/4] 기본 모델 받기: {MODEL_ID} ({REVISION[:7]})", flush=True)
    # 공개 모델이라 토큰이 필요 없다. token=False면 PC에 저장된 Hugging Face 토큰 파일을 읽지 않는다.
    snapshot_download(MODEL_ID, revision=REVISION, local_dir=BASE_DIR, token=False)
    # 받다 끊긴 뒤 Hub에 연결되지 않으면 오류 없이 넘어간다. 가중치 없는 모델을 변환하지 않게 여기서 멈춘다.
    if not (BASE_DIR / "model.safetensors").exists():
        raise SystemExit("기본 모델을 다 받지 못했습니다. 인터넷 연결을 확인하고 uv run prepare를 다시 실행하세요.")
    print(f"[2/4] GGUF 변환기 받기: llama.cpp {CONVERTER_COMMIT[:7]}", flush=True)
    fetch_converter()
    print(f"[3/4] 학습 전 모델을 GGUF로 바꿔 등록: {BASE_NAME}", flush=True)
    gguf = OUTPUTS_DIR / BASE_NAME / f"{BASE_NAME}.gguf"
    if not gguf.exists():
        gguf.parent.mkdir(parents=True, exist_ok=True)
        convert(BASE_DIR, gguf, "f16")
    register(BASE_NAME, gguf)
    return gguf


def gguf_record(gguf: Path) -> dict:
    """run 기록에 남기는 GGUF 정보. 경로는 프로젝트 폴더 기준이라 이 PC의 폴더 이름이 남지 않는다."""
    return {"file": gguf.relative_to(ROOT).as_posix(), "bytes": gguf.stat().st_size, "sha256": file_sha256(gguf)}


def training_rows() -> tuple[list[dict], list[str]]:
    """학습 문항을 검사하고 학습 예시로 바꾼다. (학습 예시, 제외한 문항)을 돌려준다. 오류가 있으면 멈춘다."""
    try:
        errors, warnings = check("train")
        questions, answers = load_set("train")
    except ValueError as exc:
        raise SystemExit(f"학습 문항 오류: {exc}") from None
    print(f"학습 문항 {len(questions)}건 검사: 오류 {len(errors)}건, 경고 {len(warnings)}건")
    for message in errors + warnings:
        print(" ", message)
    if errors:
        raise SystemExit("오류를 고친 뒤 다시 실행하세요. uv run check로 먼저 확인할 수 있습니다.")
    rows, skipped = sft_rows(questions, answers)
    for line in skipped:
        print("  제외", line)
    if not rows:
        raise SystemExit("학습 예시가 한 건도 없습니다. data/train_questions.json을 확인하세요.")
    print(f"학습 예시 {len(rows)}건, 제외 {len(skipped)}건")
    return rows, skipped


def tokenize(rows: list[dict], tokenizer, max_length: int) -> list[dict]:
    """대화를 토큰으로 바꾸고, 정답(assistant) 토큰만 loss 계산에 쓰도록 labels를 만든다."""
    examples = []
    for row in rows:
        prompt_ids = tokenizer.apply_chat_template(row["messages"][:-1], add_generation_prompt=True)
        full_ids = tokenizer.apply_chat_template(row["messages"])
        # 대화 앞부분(system·user)은 정답이 아니다. -100은 loss 계산에서 빼라는 표시다.
        labels = [-100] * len(prompt_ids) + full_ids[len(prompt_ids):]
        examples.append({"input_ids": full_ids, "attention_mask": [1] * len(full_ids), "labels": labels})
    lengths = [len(example["input_ids"]) for example in examples]
    print(f"토큰 수 최소 {min(lengths)}, 최대 {max(lengths)} (한도 {max_length})")
    if max(lengths) > max_length:
        raise SystemExit("한도보다 긴 학습 예시가 있습니다. 질문이나 정답이 너무 긴 학습 문항을 줄이거나 training.toml의 "
                         "max_length를 올리세요(GPU 메모리가 더 듭니다). 하네스를 고쳤다면 되돌리세요.")
    return examples


def fit(rows: list[dict], adapter_dir: Path, epochs: int, learning_rate: float, rank: int, max_length: int) -> dict:
    """LoRA를 학습해 어댑터를 저장한다. 7주차 ex03과 같은 순서다. 장치·step 수·평균 loss를 돌려준다."""
    import torch
    from peft import LoraConfig, get_peft_model
    from transformers import (AutoModelForCausalLM, AutoTokenizer, DataCollatorForSeq2Seq, Trainer,
                              TrainingArguments, set_seed)
    from transformers.trainer_callback import ProgressCallback

    class TrainingProgress(ProgressCallback):
        # 학습 진행 막대를 표시하고 매번 딕셔너리로 찍히는 내부 통계는 생략한다.
        def on_log(self, args, state, control, logs=None, **kwargs):
            pass

    device = "cuda" if torch.cuda.is_available() else "mps" if torch.backends.mps.is_available() else "cpu"
    if device != "cuda":
        print(f"NVIDIA GPU(CUDA)를 찾지 못해 {device}로 학습합니다. GPU보다 훨씬 오래 걸립니다.", flush=True)
    # 8GB GPU 기준으로 bf16과 gradient checkpointing으로 메모리를 줄인다. GPU가 없으면 float32로 돈다.
    dtype = torch.bfloat16 if device == "cuda" else torch.float32
    set_seed(SEED)
    # 7주차와 같이 Transformers 4.57.x의 로컬 Qwen 오탐 경고를 피하고 원래 토큰 분할 규칙을 유지한다.
    tokenizer = AutoTokenizer.from_pretrained(BASE_DIR, fix_mistral_regex=False)
    tokenizer.pad_token = tokenizer.eos_token
    examples = tokenize(rows, tokenizer, max_length)
    steps = math.ceil(len(examples) / ACCUMULATION) * epochs
    print(f"학습 예시 {len(examples)}건 × {epochs} epoch = {steps} step ({ACCUMULATION}건마다 1 step)")
    base = AutoModelForCausalLM.from_pretrained(BASE_DIR, dtype=dtype).to(device)
    print(f"모델: {MODEL_ID}@{REVISION[:7]} / dtype: {dtype} / 장치: {device}")
    model = get_peft_model(base, LoraConfig(
        task_type="CAUSAL_LM", r=rank, lora_alpha=2 * rank, target_modules=TARGETS,
    ))
    model.config.use_cache = False
    if device == "cuda":
        model.gradient_checkpointing_enable(gradient_checkpointing_kwargs={"use_reentrant": False})
        model.enable_input_require_grads()
    trainer_dir = adapter_dir.parent / "trainer"
    trainer = Trainer(
        model=model,
        args=TrainingArguments(
            output_dir=str(trainer_dir), num_train_epochs=epochs,
            per_device_train_batch_size=1, gradient_accumulation_steps=ACCUMULATION,
            learning_rate=learning_rate, logging_strategy="no", disable_tqdm=False,
            save_strategy="no", report_to="none", seed=SEED,
            use_cpu=device == "cpu", dataloader_pin_memory=False,
            optim="adamw_torch", bf16=dtype == torch.bfloat16,
        ),
        train_dataset=examples,
        # 길이를 64토큰 단위로 맞춘다. 길이가 제각각이면 GPU 메모리 조각이 쌓여 step이 많을 때 VRAM을 넘긴다.
        data_collator=DataCollatorForSeq2Seq(tokenizer, label_pad_token_id=-100, pad_to_multiple_of=64),
    )
    trainer.remove_callback(ProgressCallback)
    trainer.add_callback(TrainingProgress)
    result = trainer.train()
    model.save_pretrained(adapter_dir)
    label_adapter(adapter_dir)
    if device == "cuda":
        print(f"GPU 최대 할당 메모리: {torch.cuda.max_memory_allocated() / 2**20:.0f} MiB")
        # 예약은 PyTorch가 잡아 둔 메모리다. 할당보다 훨씬 크면 메모리 조각이 쌓인 것이다.
        print(f"GPU 최대 예약 메모리: {torch.cuda.max_memory_reserved() / 2**20:.0f} MiB")
    shutil.rmtree(trainer_dir, ignore_errors=True)
    stats = {"device": device, "steps": result.global_step, "loss": result.training_loss}
    del trainer, model, base
    gc.collect()
    if device == "cuda":
        torch.cuda.empty_cache()
    return stats


def label_adapter(adapter_dir: Path) -> None:
    """저장한 어댑터에 이 PC의 폴더 경로 대신 기본 모델의 ID와 commit을 남긴다.
    PEFT는 기본 모델을 읽은 폴더 경로를 설정 파일과 자동으로 만드는 README에 적는다."""
    path = adapter_dir / "adapter_config.json"
    config = json.loads(path.read_text(encoding="utf-8"))
    config.update(base_model_name_or_path=MODEL_ID, revision=REVISION)
    path.write_text(json.dumps(config, ensure_ascii=False, indent=2), encoding="utf-8")
    (adapter_dir / "README.md").unlink(missing_ok=True)


def merge(adapter_dir: Path, merged_dir: Path) -> None:
    """어댑터를 기본 모델에 합쳐 GGUF 변환에 쓸 모델 폴더를 만든다. 7주차 ex05와 같다."""
    import torch
    from peft import PeftModel
    from transformers import AutoModelForCausalLM, AutoTokenizer

    tokenizer = AutoTokenizer.from_pretrained(BASE_DIR, fix_mistral_regex=False)
    tokenizer.pad_token = tokenizer.eos_token
    # 병합은 CPU에서 float32로 한다. 학습을 bf16으로 했어도 어댑터 가중치는 기본 모델에 그대로 더해진다.
    base = AutoModelForCausalLM.from_pretrained(BASE_DIR, dtype=torch.float32)
    merged = PeftModel.from_pretrained(base, adapter_dir).merge_and_unload()
    merged.save_pretrained(merged_dir, safe_serialization=True)
    tokenizer.save_pretrained(merged_dir)


def build(name: str, adapter_dir: Path) -> Path:
    """저장한 어댑터로 병합 → f16 GGUF 변환 → Ollama 등록을 차례로 한다. GGUF 파일 경로를 돌려준다."""
    run_dir = OUTPUTS_DIR / name
    run_dir.mkdir(parents=True, exist_ok=True)
    merged_dir = run_dir / "merged"
    gguf = run_dir / f"{name}.gguf"
    print("[3/6] 병합", flush=True)
    started = time.perf_counter()
    try:
        merge(adapter_dir, merged_dir)
        print(f"병합 {time.perf_counter() - started:.1f}초", flush=True)
        print("[4/6] GGUF 변환 (f16)", flush=True)
        started = time.perf_counter()
        convert(merged_dir, gguf, "f16")
    finally:
        shutil.rmtree(merged_dir, ignore_errors=True)  # 병합 폴더(약 2GB)는 변환이 끝나면 지운다.
    print(f"GGUF 변환 {time.perf_counter() - started:.1f}초: {gguf.stat().st_size / 1e6:.0f} MB", flush=True)
    print(f"[5/6] Ollama 등록: {name}", flush=True)
    started = time.perf_counter()
    register(name, gguf)  # 같은 이름이 남아 있으면(기록 전에 끊긴 run) 새 파일로 바뀐다.
    print(f"Ollama 등록 {time.perf_counter() - started:.1f}초", flush=True)
    return gguf


def require_ready(name: str) -> None:
    """학습을 시작할 수 있는지 무거운 모듈을 읽기 전에 확인한다."""
    if not NAME_PATTERN.fullmatch(name):
        raise SystemExit(f"이름은 영문 소문자·숫자로 시작하고 영문 소문자·숫자·점·밑줄·하이픈만 씁니다: {name!r}")
    if not (BASE_DIR / "model.safetensors").exists() or not (CONVERTER_DIR / "convert_hf_to_gguf.py").exists():
        raise SystemExit("기본 모델이나 GGUF 변환기가 없습니다. 먼저 uv run prepare를 실행하세요.")
    require_ollama()
    if shutil.disk_usage(ROOT).free < FREE_SPACE:
        raise SystemExit("디스크 여유 공간이 4GB보다 적습니다. 쓰지 않는 run의 모델을 지운 뒤 다시 실행하세요"
                         "(ollama rm wku-run-NN, Remove-Item -Recurse -Force outputs/wku-run-NN). runs/의 기록은 지우지 않습니다.")


def train(name: str, rows: list[dict], settings: dict) -> dict:
    """학습 예시로 LoRA를 학습하고 name으로 Ollama에 등록한다. run 기록에 넣을 학습 정보를 돌려준다.
    settings는 load_settings()의 값이다. 부르기 전에 require_ready(name)로 조건을 확인한다."""
    run_dir = OUTPUTS_DIR / name
    run_dir.mkdir(parents=True, exist_ok=True)
    (run_dir / "train.jsonl").write_text(
        "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows), encoding="utf-8")
    loaded = unload_models()
    if loaded:
        print(f"학습과 VRAM을 나눠 쓰지 않도록 Ollama에 올라가 있던 모델을 내렸습니다: {', '.join(loaded)}")
    print("[2/6] LoRA 학습", flush=True)
    started = time.perf_counter()
    stats = fit(rows, run_dir / "adapter", settings["epochs"], settings["learning_rate"], settings["rank"],
                settings["max_length"])
    seconds = time.perf_counter() - started
    print(f"학습 {seconds:.1f}초 (모델 읽기 포함), 평균 loss {stats['loss']:.4f}", flush=True)
    gguf = build(name, run_dir / "adapter")
    return {"examples": len(rows), **settings, **stats, "seconds": round(seconds, 1), "gguf": gguf_record(gguf)}
