# 오픈소스 커뮤니티 특강 1교시 — 커뮤니티 파일과 이슈 환경 정보

실습 순서와 시간은 실습지의 [1교시 실습 — 내 저장소 커뮤니티 점검과 되돌리기](../../lab.md#1교시-실습--내-저장소-커뮤니티-점검과-되돌리기)에 있다. 실행 위치는 복사한 `examples` 루트이고, 이 `period1` 폴더는 설명을 읽는 곳이다.

읽을 코드: [ex01_community_files](../src/ex01_community_files/__init__.py) · [ex02_issue_env](../src/ex02_issue_env/__init__.py)

기록 양식: [커뮤니티 점검표](../community_check_template.md)를 연습 저장소의 `notes/community_check.md`로 복사해 채운다.

## 1. ex01 — 커뮤니티 파일 점검

```powershell
uv run ex01
```

`폴더>`에 점검할 저장소 폴더를 넣는다. 연습 저장소는 `examples`와 같은 작업 폴더에 있으므로 상대 경로로 넣는다.

```text
점검할 저장소 폴더를 입력하세요. 예: ..\osa-community-student01  종료: /bye
폴더> ..\osa-community-student01
```

탐색기의 「경로로 복사」처럼 앞뒤에 따옴표가 붙은 경로도 그대로 받는다. 점검이 끝나면 프롬프트가 다시 나오므로, 파일을 추가한 뒤 같은 경로를 다시 넣어 전과 후를 비교한다. 빈 줄은 건너뛰고 `/bye`로 끝낸다.

### 찾는 파일

| 출력 표지 | 찾는 이름 |
|---|---|
| `README` | `README.md` 등 |
| `LICENSE` | `LICENSE`, `LICENSE.md` 등 |
| `CONTRIBUTING` | `CONTRIBUTING.md` |
| `CODE_OF_CONDUCT` | `CODE_OF_CONDUCT.md` |
| `SECURITY` | `SECURITY.md` |
| `이슈 템플릿` | `ISSUE_TEMPLATE` 폴더나 `issue_template.md` |
| `PR 템플릿` | `pull_request_template.md`나 `PULL_REQUEST_TEMPLATE` 폴더 |

파일 이름에서 첫 `.` 앞부분을 대소문자 구분 없이 비교한다. 그래서 `license.txt`는 찾지만 `LICENSE-MIT`처럼 이름 뒤에 글자가 더 붙으면 찾지 못한다. 찾는 순서는 저장소 루트 → `docs/` → `.github/`이고 처음 찾은 하나만 보인다. GitHub 문서는 CONTRIBUTING이 여러 곳에 있으면 `.github/` → 루트 → `docs/` 순으로 쓴다고 적는다. 그래서 같은 파일을 여러 곳에 두면 `ex01`이 보여 주는 파일과 GitHub가 쓰는 파일이 다를 수 있다. 커뮤니티 파일은 한 곳에만 둔다.

### 출력 읽기

| 출력 줄 | 뜻 |
|---|---|
| `SECURITY: 있음 (.github/SECURITY.md)` 꼴 | 찾은 파일이나 폴더다. 괄호 안은 저장소 폴더 기준 경로다 |
| `PR 템플릿: 없음` 꼴 | 루트, `docs/`, `.github/` 어디에도 그 이름이 없다 |
| `LICENSE 첫 줄:` | 찾은 LICENSE 파일의 첫 줄(빈 줄은 건너뛴다). 라이선스 이름이 보통 여기에 있다 |
| `pyproject license:` | 저장소 루트 `pyproject.toml`의 `[project]` 표에 적힌 `license` 값. 3교시에 패키지를 빌드하면 이 값이 패키지 정보(`METADATA`)에 들어간다 |

| 메시지 | 뜻과 할 일 |
|---|---|
| `폴더가 없습니다: …` | 그 경로에 폴더가 없다. 상대 경로는 PowerShell의 지금 위치(`examples` 루트) 기준이다 |
| `LICENSE 첫 줄: 없음` | LICENSE를 찾지 못했거나 찾은 것이 폴더다 |
| `LICENSE 첫 줄: 빈 파일입니다` | LICENSE 파일에 글자가 없다 |
| `pyproject license: pyproject.toml이 없습니다` | 저장소 루트에 `pyproject.toml`이 없다 |
| `pyproject license: license 항목이 없습니다` | `[project]` 표에 `license`가 없다 |
| `pyproject license: pyproject.toml을 읽지 못했습니다(…)` | TOML 문법 오류다. 괄호 안에 나온 줄과 칸을 고친다 |

### ex01이 보지 못하는 것

- `ex01`은 이 PC의 폴더에 이름이 있는지만 본다. GitHub가 저장소를 어떻게 보는지는 공개 저장소로 올린 뒤 Community Standards 화면(`https://github.com/<owner>/<repo>/community`)에서 확인한다(확장 문제).
- GitHub는 LICENSE 내용을 읽어 라이선스 종류를 판정한다. `ex01`은 첫 줄만 보여 주고 종류를 판정하지 않는다.
- 계정의 공개 `.github` 저장소에 둔 커뮤니티 파일은 그 파일이 없는 저장소 전체의 기본값이 된다. `ex01`은 이 기본값을 보지 못한다. LICENSE는 기본값이 될 수 없으므로 저장소마다 넣는다.

## 2. ex02 — 이슈에 붙일 환경 정보

```powershell
uv run ex02
```

입력 없이 한 번 출력하고 끝난다. 출력은 마크다운 목록이므로 터미널에서 선택해 복사한 뒤 연습 저장소의 `notes/issue_draft.md`에 붙인다.

| 출력 줄 | 읽는 곳 |
|---|---|
| `- OS:` | Python `platform` 모듈이 읽은 운영체제 이름과 릴리스. 괄호 안은 빌드 번호와 CPU 종류다 |
| `- Python:` | 예제를 실행한 Python 버전 |
| `- git:`, `- uv:`, `- ollama:` | 각 명령에 `--version`을 붙여 실행한 출력 중 버전 숫자가 든 첫 줄 |
| `- 작업 폴더:` | 명령을 실행한 폴더. 홈 폴더 부분은 `~`로 바뀐다 |

도구 목록은 맨 위 상수 `TOOLS`다. 이슈를 낼 프로젝트에 맞게 명령 이름을 더하거나 뺀다.

| 메시지 | 뜻과 할 일 |
|---|---|
| `설치되어 있지 않습니다` | PATH에서 그 명령을 찾지 못했다. 설치했다면 PowerShell 창을 새로 열고 다시 실행한다 |
| `버전을 읽지 못했습니다` | 명령은 실행됐지만 출력에 버전 숫자가 없다 |
| `- ollama: client version is …` | Ollama 앱(서버)이 꺼져 있어 명령 자체의 버전만 읽었다. 예제는 `Warning:`으로 시작하는 경고 줄을 버린다. 앱을 켜고 다시 실행하면 `ollama version is …`가 나온다 |

### 붙이기 전에 가릴 것

`ex02`는 홈 폴더 경로만 `~`로 바꾼다. 홈 폴더 밖(예: `D:\` 아래)의 경로는 그대로 나오므로, 폴더 이름에 이름이나 학번이 들어 있으면 붙이기 전에 직접 지운다. 출력 마지막 줄의 안내대로 계정 이름, 이메일, 토큰이 없는지 한 번 더 확인한다. 이슈 초안의 나머지(재현 절차, 기대한 결과, 실제 결과)는 실습지의 3번 문제를 따른다.
