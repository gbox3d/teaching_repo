[문제은행 목록](../README.md) · [15주차 안내](../../README.md)

# w03_config_numeric_key — 설정 로더에 정수 키 하나와 범위 검사 더하기

출처: [3주차 실습](../../../week03_reproducible_python/lab.md#3교시-실습--설정-로더와-비밀정보-분리) · 권장 9분 · 영역 A 개발 환경·Git·재현

3주차 3교시 `oss-tool`의 설정 로더에 정수 키 하나를 더한다. 키 값이 정수가 아니거나 범위를 벗어나면 값 표대로 고치고 경고를 남긴다. 4주차 이후 클라이언트가 이 값을 그대로 믿고 쓸 수 있게 하는 일이다.

## 시작 파일

| 파일 | 지금 상태 |
|---|---|
| `src/oss_tool/config.py` | 3주차 3교시 설정 로더 그대로다. 키마다 기본값 < `.env` < 환경변수 < 명령 인자 순서로 값과 출처(`default`·`.env`·`env`·`arg`)를 정한다. 값 표의 키는 아직 없다 |
| `src/oss_tool/cli.py` | 3주차 그대로다. `config --json`이 키마다 `value`·`source`·`secret`을 JSON으로 쓰고, `main()`이 `logging` 출력을 stderr로 보내게 설정한다. 고치지 않는다 |
| `src/oss_tool/__init__.py`·`src/oss_tool/sysinfo.py` | 3주차 그대로다. 고치지 않는다 |
| `.env.example` | 3주차 그대로다. 값 표의 키 줄은 아직 없다 |
| `pyproject.toml`·`uv.lock`·`.python-version`·`.gitignore` | 완성본이다. 고치지 않는다 |

## 할 일

`src/oss_tool/config.py`와 `.env.example`만 고친다.

1. `config.py`의 기본값 표 `DEFAULTS`에 값 표의 키를 기본값과 함께 더한다. 기본값도 문자열로 쓴다.
2. 키마다 값과 출처를 다 정한 뒤(명령 인자까지 반영한 뒤) 그 키의 값을 검사한다.
   - 정수로 읽히지 않으면 값을 기본값으로, 출처를 `default`로 되돌린다.
   - 정수지만 값 표의 범위를 벗어나면 「범위 밖 처리」 칸대로 한다.
   - 범위 안의 정수면 값과 출처를 그대로 둔다.
   - 값은 문자열로 둔다. `config --json`의 `value`는 늘 문자열이다.
3. 검사에 걸릴 때마다 `logging`으로 WARNING 한 줄을 남긴다. 그 줄에 키 이름이 들어간다. `print`로 쓰면 stdout의 JSON에 섞여 다른 프로그램이 읽지 못한다.
4. `.env.example`에 `키=기본값` 한 줄을 더한다. 키와 기본값은 값 표대로 쓴다.
5. `.env`도 환경변수도 없는 상태에서 이 폴더에서 `uv run oss-tool config --json`을 실행하고, 출력을 `evidence/run.txt`에 붙여 넣는다.

## 확인할 것

- [ ] `.env`도 환경변수도 없을 때 `uv run oss-tool config --json`의 `OLLAMA_TIMEOUT` 항목은 값 `"180"`·출처 `default`이고 stderr에 경고가 없다.
- [ ] `.env`에 `OLLAMA_TIMEOUT=300` 줄을 두면 값 `"300"`·출처 `.env`이고, 그 상태에서 환경변수까지 주면(`OLLAMA_TIMEOUT=60`) 값 `"60"`·출처 `env`다. 두 경우 모두 경고가 없다.
- [ ] 환경변수 값이 `abc`이면 값 `"180"`·출처 `default`이고, stderr에 키 이름(`OLLAMA_TIMEOUT`)이 든 WARNING 줄이 나온다.
- [ ] 환경변수로 범위 밖 값을 주면 `0` → 값 `"180"`·출처 `default`, `-5` → 값 `"180"`·출처 `default`이고, 그때마다 stderr에 키 이름(`OLLAMA_TIMEOUT`)이 든 WARNING 줄이 나온다.
- [ ] `.env`에 `OLLAMA_TIMEOUT=0` 줄을 두면 값 `"180"`·출처 `default`이고, stderr에 키 이름(`OLLAMA_TIMEOUT`)이 든 WARNING 줄이 나온다.
- [ ] 범위 안 값(`1`·`100000`)을 환경변수로 주면 값은 준 그대로, 출처는 `env`이고 경고가 없다.
- [ ] 위 모든 경우에 종료 코드가 0이고 stdout 전체가 JSON으로 읽힌다. `--model qwen3:14b`를 주면 `OLLAMA_MODEL`의 출처가 `arg`이고, `HF_TOKEN`에 넣은 가짜 값의 원문은 stdout·stderr 어디에도 나오지 않는다.
- [ ] `.env.example`에 `OLLAMA_TIMEOUT=180` 줄이 있고, `evidence/run.txt`에 `config --json` 출력(`"OLLAMA_TIMEOUT"` 항목 포함)이 있다. `.env`는 commit에 없다.

## 힌트

- 환경변수는 PowerShell에서 `$env:OLLAMA_TIMEOUT = "값"`으로 주고, 다음 경우로 넘어가기 전에 `Remove-Item Env:OLLAMA_TIMEOUT` 명령으로 지운다. 남아 있으면 결과가 섞인다.
- `.env`는 명령을 실행하는 폴더에서 읽는다. 이 폴더에서 실행한다.
- `.env`·`evidence/run.txt`는 편집기에 붙여 넣어 UTF-8로 저장한다(Windows PowerShell 5.1의 `>`는 UTF-16으로 쓴다).
- `cli.py`의 `main()`이 `logging` 출력을 stderr로 보내게 이미 설정해 두었다. 경고는 `logging`의 로거로 남긴다.

## 이 문제의 값

| 값 | 이 문제에서 |
|---|---|
| 키 | `OLLAMA_TIMEOUT` |
| 기본값 | `180` |
| 범위 | 1 이상(상한 없음) |
| 범위 밖 처리 | 값을 기본값으로 되돌리고 출처를 `default`로 바꾼다 |

시험에서는 같은 문제를 이 표의 값만 바꿔서 낸다. 표에는 숫자·이름과 함께 경계·순서·계산식 같은 규칙 칸이 있고 이 칸도 바뀐다. 문장 구조·할 일·확인하는 방법은 그대로다.

## 받기와 실행

- 교재 저장소를 `git pull`로 최신본으로 받은 뒤 이 폴더를 통째로(이 `README.md` 포함) 자기 연습 저장소에 복사한다(예: `osa-week15/practice/w03_config_numeric_key/`).
- 복사한 폴더 안에서 환경을 만들고 실행한다. 명령: `uv sync --locked` 다음 `uv run oss-tool config --json`
- `NOTES.md`의 세 칸(바꾼 곳, 확인한 방법과 결과, 못 끝냈다면 증상·관찰·시도)을 채운다. 시험에서도 슬롯마다 같은 칸을 쓴다.
- 해답은 공개하지 않는다. 위 "확인할 것"이 모두 맞으면 된 것이다.
