# 10주차 · Python 함수와 Ollama 도구 호출

9주차에는 모델의 답을 앱 화면에 표시했다. 이번 주에는 Python 함수로 시뮬레이터의 LED를 제어한 뒤, 모델이 고른 함수와 인수를 검사해 설정한 포트의 WlEno를 제어한다. 마지막에는 같은 입력을 반복해 호출 선택과 실제 상태를 따로 확인한다.

## 목표와 교시별 결과

| 교시 | 설명·시연 20분 | 실습 30분 | 실행 |
|---|---|---|---|
| 1 | 제어 함수 분리, 연결 유지, 상태 읽기 | 수동 명령으로 LED·온습도 확인 | `uv run ex01` |
| 2 | Ollama의 호출 제안과 Python 검증 | 자연어 입력 뒤 호출·실제 상태 대조 | `uv run ex02` |
| 3 | 같은 입력의 반복 검사와 실패 분류 | 고정 평가셋 실행과 틀린 문항 비교 | `uv run ex03` |

각 교시는 설명·시연 20분, 실습 30분, 휴식 10분이다. `ex03`은 테스트 실행기다. 직접 대화할 때는 `ex02`를 사용한다. 모델은 호출할 함수와 인수를 제안하고 Python이 실행한다.

## 준비와 프로젝트 구조

Python 3.12와 uv를 준비한다. Ollama와 `qwen3.5:2b`는 `ex02`·`ex03`에만 필요하다. 시작 경로는 두 가지다.

| 사용할 자료 | 터미널을 열 위치 |
|---|---|
| [학생용 실습 ZIP](https://gbox3d.github.io/teaching_repo/open_source_ai/downloads/week10-simulator-lab.zip) | 압축을 푼 `week10-simulator-lab/` |
| `teaching_repo` 전체 checkout | `open_source_ai/weeks/week10_simulator_control/examples/` |

해당 폴더에서 `uv sync --locked`를 실행한다. ZIP과 checkout 모두 `pyproject.toml`에 지정된 `wleno==0.1.0`을 PyPI에서 설치한다. 첫 설치에는 인터넷 연결이 필요하다. ZIP을 사용할 때는 [배포본 설치 안내](distribution/README.md)를 따른다.

한 주차의 예제는 uv 프로젝트 하나다. 각 예제는 `src/`의 패키지이며 `main()`에서 시작한다. `[project.scripts]`는 `ex01`~`ex03` 명령과 함수를 연결하고, `[build-system]`의 `uv_build`는 패키지를 설치한다. scripts를 바꾸면 `uv sync --locked`를 다시 실행한다. checkout의 `period1`~`period3`에는 실행 순서를 안내하는 README만 둔다.

[2교시 HTTP 실행 코드](examples/src/ex02_tools/wleno_http.py)에서 네 도구의 `port` 인자와 WlEno 요청을 읽는다. [ex02](examples/src/ex02_tools/__init__.py)는 Ollama의 제안을 받아 실행한다. 프로젝트 생성 연습은 [실습지](lab.md), 패키지만 설치할 때는 [배포 안내](distribution/README.md#새-프로젝트에서-패키지만-설치)를 따른다.

## 시뮬레이터와 제어 범위

설치한 프로젝트 폴더에서 터미널 A를 열어 실행한다. 터미널 B도 같은 폴더에 두고 `uv run ex01`~`uv run ex03`을 실행한다.

```powershell
uv run wleno --bind 127.0.0.1
```

창 없이 실행하려면 `--no-window`를 붙인다. `ex01`·`ex03`은 TCP 8266으로 명령을 보내고 HTTP 8080에서 상태를 읽는다. `ex02`는 HTTP로 제어한다. 2교시에는 `src/ex02_tools/.env.sample`을 같은 폴더의 `.env`로 복사한다. 예시 값은 `WLENO_HTTP_PORT=8081`이다. WlEno는 `--http 8081`로 실행하고 두 번째 터미널에서 `uv run ex02`를 실행한다. `0번 LED를 켜 줘.`와 `0번 LED를 꺼 줘.`를 차례로 입력한다. 모델이 각각 `turn_on(index=0, port=8081)`과 `turn_off(index=0, port=8081)`을 제안했는지, 실행 뒤 밝기가 255에서 0이 되었는지 확인한다. REST Client에서는 `uv run ex02 --serve`로 실행기를 시작하고 같은 채팅 요청으로 켜기와 끄기를 실행한다. [2교시 실행 예](examples/period2/README.md)

| 공용 도구 (2교시에는 네 도구 모두 `port` 추가) | 보드 제어 인수 | 확인할 결과 |
|---|---|---|
| `turn_on(index)` | LED 번호 정수 0~3 | 해당 LED 밝기 255 |
| `turn_off(index)` | LED 번호 정수 0~3 | 해당 LED 밝기 0 |
| `set_brightness(index, value)` | 번호 0~3, 밝기 정수 0~255 | 해당 LED의 요청한 밝기 |
| `read_environment()` | 인수 없음 | 현재 온도·습도 |

번호와 밝기에 `True`·`False`를 허용하지 않는다. 모델에는 위 네 함수만 제공하며 센서 값을 바꾸는 `POST /set`을 제공하지 않는다. 온습도는 시뮬레이터의 모의 값이다.

`ex01`·`ex03`에서 TCP로 연결하면 `hello` 이벤트를 먼저 받는다. 라이브러리는 이벤트 행을 건너뛰고 명령 응답을 읽는다. TCP 연결·해제 후에도 LED 상태는 유지된다.

2교시는 제안을 검증한 뒤 같은 PC의 해당 포트로 LED 요청(`POST /leds`)이나 온습도 조회(`GET /state`)를 보낸다. 3교시 고정 평가에서는 공용 도구 정의와 `Board.execute()`를 사용하며 포트는 평가 인수에 포함하지 않는다.

## 자료와 완료 기준

[한국어 슬라이드](slides.md) · [English slides](slides_en.md) · [실습지](lab.md) · [따라하기](walkthrough.md) · [예제](examples/README.md)

- [ ] 수동 입력과 모델의 도구 호출로 같은 LED를 제어하고 인수와 밝기를 대조했다.
- [ ] 모델의 함수 이름·인수와 Python 검증 결과를 구분했다.
- [ ] 연결을 유지하며 `GET /state`의 LED 값과 온습도를 대조했다.
- [ ] 범위 밖 번호·밝기와 불리언을 거부하는 이유를 설명했다.
- [ ] 같은 평가셋의 성공·실패와 실제 측정 시간을 기록했다.
- [ ] 틀린 문장을 `ex02`에 다시 입력해 두 제안을 비교하고 다음 확인 방법을 적었다.

실측 전에는 정확도·속도를 예상 숫자로 채우지 않는다. 다음 주에는 같은 제어 함수와 평가 입력으로 [Needle3](../week11_tiny_tool_calling/README.md)를 비교한다.

## 참고 자료

[Ollama 도구 호출](https://docs.ollama.com/capabilities/tool-calling) · [시뮬레이터](../../../tools/wleno/README.md)
