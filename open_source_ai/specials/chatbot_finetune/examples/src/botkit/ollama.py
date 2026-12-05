"""로컬 Ollama의 상태 조회와 모델 내리기. 학습 전 조건 확인과 평가 기록에 쓴다. 채점 자체에는 쓰지 않는다."""

import json
import os
import re
import shutil
import subprocess
import time
from urllib.request import ProxyHandler, Request, build_opener

OLLAMA_HOST = "http://127.0.0.1:11434"  # 하네스가 요청을 보내는 서버와 같다.
UNLOAD_WAIT = 15.0  # 모델을 내리라고 한 뒤 실제로 내려갈 때까지 기다리는 최대 시간(초)


def fetch(path: str, body: dict | None = None) -> dict:
    """Ollama API를 조회한다. body가 있으면 JSON을 보내는 POST 요청이다(/api/show)."""
    # 로컬 요청은 운영체제·환경 변수의 외부 프록시를 거치지 않는다.
    request = Request(OLLAMA_HOST + path) if body is None else Request(
        OLLAMA_HOST + path, data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json"}, method="POST")
    with build_opener(ProxyHandler({})).open(request, timeout=5) as response:
        return json.load(response)


def registered_models() -> dict[str, str]:
    """Ollama에 등록된 모델 이름 → digest 앞 12자리(ollama list의 ID). 연결하지 못하면 안내하고 멈춘다."""
    try:
        models = fetch("/api/tags")["models"]
    except OSError as exc:
        raise SystemExit(f"Ollama에 연결하지 못했습니다({exc}). Ollama를 켠 뒤 다시 실행하세요.") from None
    return {model["name"]: model["digest"][:12] for model in models}


def tagged(name: str) -> str:
    """Ollama는 태그를 생략한 이름을 latest로 등록한다."""
    return name if ":" in name else f"{name}:latest"


def model_sha256(name: str) -> str | None:
    """등록된 모델의 GGUF 파일 sha256. ollama show --modelfile의 FROM 줄에 있는 값과 같다.
    Ollama는 GGUF를 sha256-<값> 이름으로 저장하므로 올리고 받아도 이 값은 그대로다(모델 ID는 바뀐다)."""
    modelfile = fetch("/api/show", {"model": name}).get("modelfile", "")
    match = re.search(r"^FROM\s.*?sha256[-:]([0-9a-f]{64})", modelfile, re.MULTILINE)
    return match.group(1) if match else None


def loaded_models() -> list[str]:
    """Ollama가 메모리에 올려 둔 모델 이름."""
    return [model["name"] for model in fetch("/api/ps").get("models", [])]


def unload_models() -> list[str]:
    """Ollama가 올려 둔 모델을 모두 내리고 그 이름을 돌려준다.
    학습은 VRAM을 비우려고, 평가는 매번 모델을 새로 올린 같은 상태에서 재려고 쓴다."""
    names = loaded_models()
    env = dict(os.environ, OLLAMA_HOST=OLLAMA_HOST)
    for name in names:
        subprocess.run(["ollama", "stop", name], env=env, capture_output=True, check=False)
    # ollama stop은 내리라는 요청만 하고 돌아온다. 실제로 내려간 것을 확인하고 다음 단계로 간다.
    deadline = time.monotonic() + UNLOAD_WAIT
    while names and loaded_models():
        if time.monotonic() > deadline:
            raise SystemExit(f"Ollama가 모델을 내리지 못했습니다: {', '.join(loaded_models())}. "
                             "다른 터미널의 chat·train·verify를 끝낸 뒤 다시 실행하세요.")
        time.sleep(0.5)
    return names


def require_ollama() -> dict[str, str]:
    """ollama 명령과 서버가 모두 있는지 확인하고 등록된 모델 목록을 돌려준다."""
    if shutil.which("ollama") is None:
        raise SystemExit("ollama 명령을 찾지 못했습니다. Ollama를 설치하고 새 터미널에서 다시 실행하세요.")
    return registered_models()
