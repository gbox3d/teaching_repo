# 오픈소스 커뮤니티 특강 실행 예제

한 uv 프로젝트에서 여섯 명령을 실행한다. 명령은 복사한 `examples` 루트(`pyproject.toml`이 있는 폴더)에서 실행하고, `period1`~`period3` README는 그 교시의 입력과 출력 읽는 법을 안내한다. 예제는 공개 정보와 이 PC의 파일만 읽는다. 로그인과 토큰이 필요 없고 모델 파일을 내려받지 않는다.

| 교시 | 안내 | 소스 | 실행 |
|---|---|---|---|
| 1 | [커뮤니티 파일과 이슈 환경 정보](period1/README.md) | [ex01_community_files](src/ex01_community_files/__init__.py), [ex02_issue_env](src/ex02_issue_env/__init__.py) | `uv run ex01`, `uv run ex02` |
| 2 | [모델의 출처와 족보](period2/README.md) | [ex03_ollama_origin](src/ex03_ollama_origin/__init__.py), [ex04_hub_metadata](src/ex04_hub_metadata/__init__.py) | `uv run ex03`, `uv run ex04` |
| 3 | [패키지 판단 카드와 lock 항목](period3/README.md) | [ex05_pypi_card](src/ex05_pypi_card/__init__.py), [ex06_lock_entry](src/ex06_lock_entry/__init__.py) | `uv run ex05`, `uv run ex06` |

기록 양식은 [커뮤니티 점검표](community_check_template.md)(1교시), [족보 추적표](lineage_template.md)(2교시), [패키지 판단 카드](package_card_template.md)(3교시)다. 연습 저장소의 `notes/` 폴더에 복사해 채운다.

## 수업 전 준비

교재의 이 폴더를 작업 폴더 `$HOME\osa-practice\community-special\examples`로 통째로 복사하고 그 루트에서 실행한다. 복사 명령은 [실습지의 공통 규칙](../lab.md#공통-규칙)에 있다.

```powershell
$env:PYTHONUTF8=1
ollama list
uv sync
```

- `$env:PYTHONUTF8=1`은 Python을 UTF-8 모드로 실행하게 한다. 입출력의 기본 인코딩이 cp949 대신 UTF-8이 된다. 지금 연 PowerShell 창에만 적용되므로 새 창을 열면 다시 실행한다.
- `ollama list`에 `qwen3.5:2b`가 있어야 한다. 없으면 수업 전에 받아 둔다. 수업 중에는 모델을 내려받지 않는다.
- `uv sync`는 `uv.lock`에 적힌 버전 그대로 `huggingface_hub`와 `ollama`(Python 클라이언트)를 `.venv`에 설치한다.
- 인터넷이 필요한 명령은 `ex04`(Hugging Face)와 `ex05`(PyPI)다. 입력 한 줄에 요청을 한 번 보낸다. 나머지 넷은 이 PC의 파일과 Ollama만 읽는다.

## 명령과 바꿔 볼 상수

`ex02`를 뺀 다섯 명령은 프롬프트에서 한 줄씩 입력받는다. 빈 줄은 건너뛰고 `/bye`로 끝낸다. `ex02`는 입력 없이 한 번 출력하고 끝난다.

| 명령 | 프롬프트 | 하는 일 | 바꿔 볼 상수 |
|---|---|---|---|
| `uv run ex01` | `폴더>` | 저장소 폴더에서 커뮤니티 파일 일곱 가지의 위치, LICENSE 첫 줄, `pyproject.toml`의 license 읽기 | `PLACES`, `ITEMS` |
| `uv run ex02` | 없음 | 이슈에 붙일 환경 정보 목록 만들기. 홈 경로는 `~`로 가린다 | `TOOLS` |
| `uv run ex03` | `모델>` | 로컬 Ollama API로 받아 둔 모델의 digest·계열·크기·양자화·FROM·라이선스 읽기 | `DIGEST_CHARS`, `LICENSE_LINES` |
| `uv run ex04` | `저장소>` | 토큰 없이 Hugging Face 저장소 정보(commit·라이선스·게이트·원본 모델 등) 읽기 | `SHOW_TAGS` |
| `uv run ex05` | `패키지>` | PyPI JSON API로 패키지 판단 카드 만들기 | `INDEX_URL`, `USER_AGENT`, `TIMEOUT` |
| `uv run ex06` | `패키지>` | `uv.lock`에서 패키지 하나의 버전·받는 곳·hash·올린 시각 읽기 | `LOCK_FILE`, `HASH_CHARS`, `SHOW_NAMES` |

바꿔 볼 값은 파일 맨 위의 대문자 상수다. 값을 고치고 같은 명령을 다시 실행해 출력을 비교한다.

## `main()`·`[build-system]`·`[tool.uv]`의 역할

`uv run ex01`은 `pyproject.toml`의 `[project.scripts]`에서 `ex01 = "ex01_community_files:main"`을 찾아 그 패키지의 `main()` 함수를 실행한다. 명령 이름이 함수 하나를 가리키므로 예제마다 `def main()`이 진입점이다.

`[build-system]`의 `uv_build`는 `src/` 아래 여섯 패키지를 설치할 수 있는 패키지로 만드는 빌드 도구다. `uv sync`가 이 도구로 프로젝트를 `.venv`에 설치할 때 `ex01`~`ex06` 명령이 생긴다. 패키지 이름(`ex01_community_files` 등)이 프로젝트 이름(`osa-special-oss-communities`)과 다르므로 `[tool.uv.build-backend]`의 `module-name`에 여섯 이름을 적어 둔다.

`[project.scripts]`나 `module-name`을 고쳤으면(명령을 더하거나 이름을 바꿨으면) `uv sync`를 다시 실행해 명령을 새로 설치한다. 예제 코드(`__init__.py`)만 고쳤다면 같은 명령을 다시 실행하면 된다.

`[tool.uv]`의 `exclude-newer = "7 days"`는 3교시 슬라이드의 유예 습관을 이 프로젝트에 적용한 것이다. `uv lock`은 올라온 지 7일이 안 된 릴리스를 고르지 않으므로 `uv.lock`에는 PyPI 최신 버전보다 한두 단계 이전 버전이 들어 있을 수 있다. `ex05`가 보여 주는 PyPI 최신 버전과 `ex06`이 보여 주는 lock 버전을 비교해 본다. 이 설정은 uv 0.9.17 이상이 읽는다. 그보다 오래된 uv는 `uv sync`에서 lock을 다시 만든다.

## 시험

`tests/test_examples.py`는 여섯 예제의 출력 줄과 실패 안내를 확인한다. 네트워크와 Ollama는 `unittest.mock`으로 대신하므로 인터넷과 Ollama 없이 돈다.

```powershell
uv run --frozen python -B -m unittest discover -s tests
```

## 막히는 곳

| 증상 | 확인할 것 |
|---|---|
| `error: Failed to spawn: ex01`(`cause: program not found`) | examples 폴더 밖에서 실행했다. examples 루트로 옮겨 다시 실행한다 |
| `UnicodeEncodeError: 'cp949' codec can't encode character` | `$env:PYTHONUTF8=1`을 실행한 PowerShell 창에서 다시 실행한다 |
| `uv sync`가 내려받기 오류로 끝난다 | 인터넷 연결과 PyPI 접속을 확인한다. 막혀 있으면 조교에게 알린다 |
| `Ollama 서버에 연결하지 못했습니다.` | Ollama 앱을 켜고 다시 실행한다. 이 안내는 `ex03`에서만 나온다 |
| `이 PC에 받아 둔 모델이 아닙니다.` | `ollama list`로 이름과 태그를 확인한다. 수업 중에는 모델을 내려받지 않는다 |
| `Hub에서 정보를 받지 못했습니다.` | 인터넷 연결을 확인한다. 둘째 줄이 `오류: HfHubHTTPError`면 Hub가 오류 상태로 답한 것이다. 실습실 전체가 공인 IP 하나를 나눠 쓰면 로그인 없는 요청 한도에 걸릴 수 있으므로 몇 분 뒤 다시 한다 |
| `PyPI에 연결하지 못했습니다.` | 인터넷 연결을 확인한다. `TIMEOUT`초 안에 답이 없어도 이 안내가 나온다 |
| `uv.lock 파일이 없습니다:` | examples 폴더를 통째로 복사하지 않았거나 `LOCK_FILE` 값이 틀렸다 |
