"""uv.lock에서 패키지 하나의 항목(버전, 받는 곳, hash, 올린 시각)을 읽는다."""

import re
import tomllib
from pathlib import Path

LOCK_FILE = Path(__file__).resolve().parents[2] / "uv.lock"  # src/ex06_lock_entry/의 두 단계 위 = examples 폴더
HASH_CHARS = 16  # hash에서 보여 줄 앞자리 수
SHOW_NAMES = 10  # 없는 이름을 넣었을 때 보여 줄 lock 속 이름 수


def normalize(name):
    """PEP 503 이름 규칙: 대소문자를 가리지 않고 -, _, . 가 이어진 곳을 - 하나로 본다."""
    return re.sub(r"[-_.]+", "-", name).lower()


def load_packages(lock_file):
    data = tomllib.loads(lock_file.read_text(encoding="utf-8"))
    return {normalize(package["name"]): package for package in data.get("package", [])}


def file_lines(label, item):
    algorithm, digest = item["hash"].split(":", 1)
    return [
        f"{label}: {item['url'].rsplit('/', 1)[-1]}",
        f"  hash: {algorithm} {digest[:HASH_CHARS]}…",
        f"  올린 시각: {item.get('upload-time', '기록 없음')}",
    ]


def entry_lines(package):
    source = ", ".join(f"{key} {value}" for key, value in package.get("source", {}).items())
    wheels = package.get("wheels", [])
    lines = [
        f"이름: {package['name']}",
        f"버전: {package.get('version', '기록 없음')}",
        f"받는 곳: {source or '기록 없음'}",
    ]
    lines += file_lines("sdist", package["sdist"]) if "sdist" in package else ["sdist: 없음"]
    lines.append(f"wheel 수: {len(wheels)}")
    lines += file_lines("첫 wheel", wheels[0]) if wheels else ["첫 wheel: 없음"]
    return lines


def main():
    if not LOCK_FILE.is_file():
        print(f"uv.lock 파일이 없습니다: {LOCK_FILE}")
        print("examples 폴더에서 uv lock을 먼저 실행하거나 LOCK_FILE 값을 확인하세요.")
        return
    packages = load_packages(LOCK_FILE)
    print(f"uv.lock에 든 패키지 {len(packages)}개 중 하나의 이름을 입력하세요. 예: huggingface-hub  종료: /bye")
    while True:
        name = input("패키지> ").strip()
        if name == "/bye":
            break
        if not name:
            continue
        package = packages.get(normalize(name))
        if package is None:
            names = sorted(packages)
            more = f" 외 {len(names) - SHOW_NAMES}개" if len(names) > SHOW_NAMES else ""
            print(f"uv.lock에 없는 이름입니다. lock에 든 이름: {', '.join(names[:SHOW_NAMES])}{more}")
            continue
        for line in entry_lines(package):
            print(line)
