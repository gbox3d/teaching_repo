"""저장소 폴더에 GitHub 커뮤니티 파일이 있는지, 어디 있는지 점검한다."""

import tomllib
from pathlib import Path

PLACES = ["", "docs", ".github"]  # 루트 → docs/ → .github/ 순으로 찾는다
ITEMS = {  # 출력 이름: 찾을 파일·폴더 이름(확장자를 빼고 대소문자는 가리지 않는다)
    "README": "readme",
    "LICENSE": "license",
    "CONTRIBUTING": "contributing",
    "CODE_OF_CONDUCT": "code_of_conduct",
    "SECURITY": "security",
    "이슈 템플릿": "issue_template",
    "PR 템플릿": "pull_request_template",
}


def find(folder, stem):
    """stem 이름의 파일이나 폴더를 PLACES 순서로 찾아 folder 기준 경로를 돌려준다."""
    for place in PLACES:
        base = folder / place
        if base.is_dir():
            for entry in sorted(base.iterdir()):
                if entry.name.split(".")[0].lower() == stem:
                    return entry.relative_to(folder).as_posix()
    return None


def first_line(path):
    for line in path.read_text(encoding="utf-8-sig", errors="replace").splitlines():
        if line.strip():
            return line.strip()
    return "빈 파일입니다"


def pyproject_license(folder):
    path = folder / "pyproject.toml"
    if not path.is_file():
        return "pyproject.toml이 없습니다"
    try:
        project = tomllib.loads(path.read_text(encoding="utf-8-sig")).get("project", {})
    except tomllib.TOMLDecodeError as error:
        return f"pyproject.toml을 읽지 못했습니다({error})"
    return str(project.get("license", "license 항목이 없습니다"))


def check_lines(folder):
    found = {name: find(folder, stem) for name, stem in ITEMS.items()}
    lines = [f"{name}: 있음 ({path})" if path else f"{name}: 없음" for name, path in found.items()]
    license_file = folder / found["LICENSE"] if found["LICENSE"] else None
    lines.append("LICENSE 첫 줄: " + (first_line(license_file) if license_file and license_file.is_file() else "없음"))
    lines.append("pyproject license: " + pyproject_license(folder))
    return lines


def main():
    print("점검할 저장소 폴더를 입력하세요. 예: ..\\osa-community-student01  종료: /bye")
    while True:
        text = input("폴더> ").strip().strip("\"'")
        if text == "/bye":
            break
        if not text:
            continue
        folder = Path(text).expanduser()
        if not folder.is_dir():
            print(f"폴더가 없습니다: {text}")
            continue
        for line in check_lines(folder):
            print(line)
