"""하네스 파일(student_bot/__init__.py)을 이 프로세스에서 실행하지 않고 다룬다.
채점하는 프로세스는 정답을 들고 있으므로 하네스를 import하지 않는다. 하네스 코드는 워커 프로세스와 학습 예시 만들기에서만 실행한다."""

import ast
import hashlib
import os
import re
import subprocess
import sys
from importlib.util import find_spec
from pathlib import Path


def harness_path() -> Path:
    """student_bot 패키지의 __init__.py 위치. 위치만 찾고 import하지 않는다."""
    spec = find_spec("student_bot")
    if spec is None or spec.origin is None:
        raise SystemExit("student_bot 패키지를 찾지 못했습니다. src/student_bot/__init__.py가 있는지 확인하세요.")
    return Path(spec.origin)


def harness_model() -> str:
    """하네스 맨 위의 MODEL = "이름" 줄에서 이름을 읽는다."""
    path = harness_path()
    try:
        tree = ast.parse(path.read_bytes())  # 바이트로 넘기면 import할 때처럼 BOM과 인코딩 선언을 처리한다.
    except SyntaxError as exc:
        raise SystemExit(f"하네스에 문법 오류가 있습니다: {path.name} {exc.lineno}행 {exc.msg}") from None
    for node in reversed(tree.body):  # MODEL을 두 번 적었으면 실행 결과처럼 마지막 줄이 쓰인다.
        if isinstance(node, ast.Assign) and any(isinstance(target, ast.Name) and target.id == "MODEL"
                                                for target in node.targets):
            if isinstance(node.value, ast.Constant) and isinstance(node.value.value, str):
                return node.value.value
    raise SystemExit('하네스에 MODEL = "이름" 줄이 없습니다. src/student_bot/__init__.py 맨 위를 확인하세요.')


def harness_digest() -> str:
    """하네스 파일 내용의 sha256 앞 12자리. 어느 하네스로 학습하고 쟀는지 기록할 때 쓴다.
    줄바꿈 방식과 MODEL 줄의 값은 구분하지 않는다. MODEL은 제출할 때 바꾸는 줄이라 하네스를 고친 것으로 보지 않는다."""
    text = harness_path().read_text(encoding="utf-8")
    text = re.sub(r"(?m)^MODEL\s*=.*$", 'MODEL = ""', text)
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]


def check_harness() -> None:
    """하네스를 별도 프로세스에서 한 번 불러 본다. 불러오지 못하면 그 오류를 보여 주고 멈춘다.
    확인 없이 평가를 시작하면 문항마다 워커가 같은 오류로 다시 뜬다."""
    code = "import student_bot; assert callable(getattr(student_bot, 'answer', None)), 'answer(question) 함수가 없습니다'"
    result = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, encoding="utf-8",
                            errors="replace", env=dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUTF8="1"))
    if result.returncode != 0:
        print(result.stderr[-2000:])
        raise SystemExit("하네스(src/student_bot/__init__.py)를 불러오지 못했습니다. 위 오류를 고친 뒤 다시 실행하세요.")
