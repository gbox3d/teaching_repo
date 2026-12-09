"""이 PC의 Ollama에 받아 둔 모델이 어디서 왔는지 로컬 API로 읽는다. 모델을 내려받지 않는다."""

import ollama

DIGEST_CHARS = 12  # digest와 blob 이름에서 보여 줄 앞자리 수
LICENSE_LINES = 3  # 라이선스 글에서 보여 줄 줄 수


def find_model(name):
    """받아 둔 모델 목록에서 같은 이름을 찾는다. 태그를 빼면 Ollama처럼 latest로 본다."""
    for model in ollama.list().models:
        if model.model in (name, name + ":latest"):
            return model
    return None


def blob_names(modelfile):
    """Modelfile의 FROM 줄에서 경로를 빼고 blob 파일 이름(sha256-…)만 남긴다."""
    names = []
    for line in modelfile.splitlines():
        if line.startswith("FROM "):
            name = line[5:].strip().replace("\\", "/").rsplit("/", 1)[-1]
            names.append(name[:len("sha256-") + DIGEST_CHARS] if name.startswith("sha256-") else name)
    return names


def origin_lines(model, info):
    details = info.details or model.details
    license_lines = [line.strip() for line in (info.license or "").splitlines() if line.strip()]
    lines = [
        f"이름: {model.model}",
        f"digest: {model.digest[:DIGEST_CHARS]}",
        f"계열: {details.family}",
        f"크기: {details.parameter_size} (파일 {model.size / 1e9:.2f} GB)",
        f"양자화: {details.quantization_level}",
        f"FROM: {', '.join(blob_names(info.modelfile or '')) or '없음'}",
        "라이선스:" if license_lines else "라이선스: 모델에 라이선스 글이 없습니다",
    ]
    return lines + [f"  {line}" for line in license_lines[:LICENSE_LINES]]


def main():
    print("이 PC의 Ollama에 받아 둔 모델 이름을 입력하세요. 예: qwen3.5:2b  종료: /bye")
    while True:
        name = input("모델> ").strip()
        if name == "/bye":
            break
        if not name:
            continue
        try:
            model = find_model(name)
            if model is None:
                print("이 PC에 받아 둔 모델이 아닙니다. 이 예제는 모델을 내려받지 않습니다. ollama list로 이름을 확인하세요.")
                continue
            info = ollama.show(model.model)
        except ConnectionError:
            print("Ollama 서버에 연결하지 못했습니다. Ollama 앱이 켜져 있는지 확인하세요.")
            continue
        for line in origin_lines(model, info):
            print(line)
