"""이슈에 붙일 환경 정보를 모은다. 홈 경로는 ~로 가린다."""

import platform
import re
import subprocess
from pathlib import Path

TOOLS = ["git", "uv", "ollama"]


def tool_version(tool):
    try:
        result = subprocess.run([tool, "--version"], capture_output=True, text=True,
                                encoding="utf-8", errors="replace")
    except FileNotFoundError:
        return "설치되어 있지 않습니다"
    for line in (result.stdout + "\n" + result.stderr).splitlines():
        if re.search(r"\d+\.\d+", line):  # 버전 숫자가 든 줄만 쓰고 경고 문구는 버린다
            return line.removeprefix("Warning:").strip()
    return "버전을 읽지 못했습니다"


def hide_home(text, home):
    return text.replace(str(home), "~")


def env_lines(cwd, home):
    lines = [
        f"- OS: {platform.system()} {platform.release()} ({platform.version()}, {platform.machine()})",
        f"- Python: {platform.python_version()}",
    ]
    lines += [f"- {tool}: {tool_version(tool)}" for tool in TOOLS]
    lines.append(f"- 작업 폴더: {cwd}")
    return [hide_home(line, home) for line in lines]


def main():
    print("이슈에 붙일 환경 정보입니다. 홈 경로는 ~로 가렸습니다.")
    print()
    for line in env_lines(Path.cwd(), Path.home()):
        print(line)
    print()
    print("붙이기 전에 계정 이름, 이메일, 토큰이 들어 있지 않은지 한 번 더 확인하세요.")
