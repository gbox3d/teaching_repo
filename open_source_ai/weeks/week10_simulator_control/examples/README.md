# 10주차 실행 예제

전체 `teaching_repo` checkout에서는 이 `examples/`가 실행 위치다. 저장소 없이 시작하려면 [실습 ZIP 설치 안내](../distribution/README.md)를 따라 압축을 푼 `week10-simulator-lab/`을 사용한다. 두 경로의 설치·실행 명령은 같다. `period1`~`period3`은 checkout에서 읽는 안내 README다.

| 교시 | 안내 | 소스 | 실행 |
|---|---|---|---|
| 1 | [Python 수동 명령](period1/README.md) | [ex01_manual](src/ex01_manual/__init__.py) | `uv run ex01` |
| 2 | [Ollama 도구 호출](period2/README.md) | [ex02_tools](src/ex02_tools/__init__.py) | `uv run ex02` |
| 3 | [같은 모델의 고정 평가](period3/README.md) | [ex03_check](src/ex03_check/__init__.py) | `uv run ex03` |

`ex01`은 `on 0`·`off 0`·`pwm 1 128`·`sensor`를 입력하는 수동 명령 대화, `ex02`는 Ollama 자연어 대화, `ex03`은 평가 실행기다. 평가 중 틀린 입력을 직접 다시 넣을 때는 `ex02`로 돌아간다.

## 설치와 실행

```powershell
uv sync --locked
```

Python 3.12를 사용한다. ZIP과 checkout 모두 `pyproject.toml`의 `wleno==0.1.0`을 PyPI에서 설치한다. 첫 설치에는 인터넷 연결이 필요하다. 패키지 하나에 시뮬레이터와 제어 API가 들어 있다. 각 예제의 `main()`을 `[project.scripts]`가 명령으로 연결한다. `[build-system]`의 `uv_build`가 `src/` 패키지를 설치하며 scripts 수정 뒤에는 `uv sync --locked`를 다시 실행한다. 프로젝트 생성 연습은 [실습지](../lab.md)의 수업 전 준비에 있다.

터미널 A를 같은 프로젝트 폴더에서 열어 시뮬레이터를 켜 둔다.

```powershell
uv run wleno --bind 127.0.0.1
```

터미널 B도 같은 폴더에서 열어 `uv run ex01`을 실행한다. 창 없는 검증에는 터미널 A의 명령에 `--no-window`를 추가한다. 대화 예제는 빈 줄을 건너뛰고 `/bye`로 종료한다. ex01은 Ollama 없이 실행하며, ex02·ex03은 Ollama와 `qwen3.5:2b`가 필요하다. 입력 반복과 대화 이력 유지는 구분한다.

## 공용 코드와 평가 자료

[ex02의 main()](src/ex02_tools/__init__.py)은 Ollama에 현재 문장과 도구 명세를 보내고 제안된 호출을 출력한다. [wleno_http.py](src/ex02_tools/wleno_http.py)는 도구 인자를 검사한 뒤 설정한 `port`에 HTTP 요청을 보낸다. ex02와 REST Client는 `src/ex02_tools/.env`의 `WLENO_HTTP_PORT`를 시스템 메시지에 넣는다. REST Client로 실습할 때는 `uv run ex02 --serve`를 켜고 `POST http://127.0.0.1:8765/api/chat`을 보낸다. 응답에서 `tool_calls`, `results`, `state.leds`를 비교한다. ex03은 [shared](src/shared/__init__.py)의 `predict()`로 공용 도구 정의를 보내며, 평가 결과는 [run_case()](src/ex03_check/__init__.py)와 [summarize()](src/ex03_check/report.py)에서 읽는다.

새 프로젝트에 패키지만 설치할 때는 `uv add wleno`를 사용한다. 프로젝트 생성부터 실행까지는 [패키지 설치 안내](../distribution/README.md#새-프로젝트에서-패키지만-설치)를 따른다.

공용 [control_cases.json](../../../../tools/wleno/control/data/control_cases.json)은 한글 8·영어 8, 호출 10·무호출 6의 16문항이다. 예열 1회는 집계에서 제외한다. 문항마다 LED를 `[0, 64, 128, 255]`로 복원하며 모델 추론 시간과 준비 시간을 분리한다. 지표 정의는 [실습지](../lab.md#고정-평가셋과-측정-기준)를 따른다.

ex02는 사용자가 입력한 문장을 모델에 보낸다. ex03은 파일의 `query`만 모델에 보내고 `calls`는 채점할 정답으로 보관한다. 예를 들어 `query`가 `0번 LED를 켜 주세요`이면 기대 호출은 `[{"name": "turn_on", "arguments": {"index": 0}}]`이다. 정답 호출을 모델 입력에 포함하지 않는다.

## 실행 결과 확인

`ex01`·`ex03`은 TCP 8266으로 명령을 보내고 HTTP 8080의 `GET /state`로 결과를 확인한다. 2교시를 처음 시작할 때 `Copy-Item src/ex02_tools/.env.sample src/ex02_tools/.env`로 설정 파일을 만든다. 예시 값 `WLENO_HTTP_PORT=8081`에 맞춰 터미널 A에서 `uv run wleno --bind 127.0.0.1 --http 8081`을, 터미널 B에서 `uv run ex02`를 실행한다. `0번 LED를 켜 줘.`에 이어 `0번 LED를 꺼 줘.`를 입력한다. `http://127.0.0.1:8081/state`의 `leds[0]`이 차례로 255와 0인지 확인한다. 3교시로 넘어갈 때는 시뮬레이터를 기본 포트로 다시 실행한다.

함수는 `turn_on(index)`, `turn_off(index)`, `set_brightness(index, value)`, `read_environment()` 네 개다. 번호 0~3·밝기 0~255의 정수만 허용하고 불리언은 거부한다. 센서 값을 바꾸는 `POST /set`은 모델 도구가 아니다.
