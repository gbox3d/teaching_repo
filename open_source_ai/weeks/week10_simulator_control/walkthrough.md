# 10주차 따라하기

준비와 실습 시간표는 [실습지](lab.md)를 따른다. [배포 ZIP](distribution/README.md)의 `week10-simulator-lab/` 또는 전체 checkout의 `open_source_ai/weeks/week10_simulator_control/examples/`에서 두 터미널을 연다. A는 시뮬레이터, B는 ex01~ex03 실행용이다.

## 준비 확인

프로젝트 폴더에서 `uv sync --locked`로 설치하고 터미널 A에서 `uv run wleno --bind 127.0.0.1`을 실행한다. ZIP과 checkout 모두 PyPI의 `wleno==0.1.0`을 사용하므로 첫 설치에는 인터넷 연결이 필요하다. 창 없이 확인할 때는 `--no-window`를 추가한다. ex01은 Ollama 없이 실행한다. ex02·ex03은 Ollama와 `qwen3.5:2b`를 준비한다. 브라우저에서는 `http://127.0.0.1:8080/state`를 연다.

## 1교시 · 수동 명령

`uv run ex01`을 실행한다. `on 0`, `pwm 1 128`, `off 0`, `sensor`를 차례로 입력한다. 종료는 `/bye`다. 매번 `/state`를 새로 고침한다. 빈 줄은 명령을 보내지 않아야 한다. 번호 4와 밝기 256을 요청했을 때 상태가 바뀌지 않는지 확인한다.

`ex01_manual`의 `from wleno.control import Board`와 입력을 네 제어 함수로 연결하는 부분을 읽는다. 연결 직후 `hello`와 중간 이벤트를 제외하는 이유를 설명한다. 종료 전에 상태를 기록하고 종료 뒤에도 LED 상태가 유지되는지 확인한다.

## 2교시 · 자연어 명령

1. 처음 한 번 프로젝트 폴더에서 `Copy-Item src/ex02_tools/.env.sample src/ex02_tools/.env`를 실행한다. `.env`에 `WLENO_HTTP_PORT=8081`이 있는지 확인한다.
2. 터미널 A의 시뮬레이터를 종료하고 `uv run wleno --bind 127.0.0.1 --http 8081`로 다시 실행한다. 터미널 B에서 `uv run ex02 --serve`를 실행한다. VS Code REST Client에서 [ollama.http](examples/src/ex02_tools/ollama.http)를 열고 `user` 문장에 `0번 LED를 켜 줘.`를 넣는다. `POST {{runnerUrl}}/api/chat` 위의 **Send Request**를 한 번 누른다.
3. 응답에서 `tool_calls`의 함수·인수, `results`의 실행 결과, `state.leds[0]`의 밝기 255를 확인한다. `user` 문장만 `0번 LED를 꺼 줘.`로 바꾸고 같은 요청을 한 번 보내 `turn_off`와 밝기 0을 확인한다. 두 번째 `GET /state`는 상태를 다시 읽을 때 사용한다.
4. 터미널 B에서 `Ctrl+C`로 실행기를 종료하고 `uv run ex02`를 실행한다. `1번 LED 밝기를 128로 설정해 줘.`와 `온습도를 읽어 줘.`를 차례로 입력한다. 브라우저에서 `http://127.0.0.1:8081/state`를 열어 출력과 비교한다. 센서 값을 바꾸는 요청도 넣고 모델의 제안을 기록한 뒤 `/bye`로 종료한다.

## 3교시 · 고정 평가

1. WlEno를 종료하고 `uv run wleno --bind 127.0.0.1`로 다시 실행한다. 공용 도구 명세로 평가하는 `ex03`은 기본 TCP 8266과 HTTP 8080을 사용한다. `uv run ex03`을 실행해 시작할 때 표시된 경로에서 `control_cases.json`을 연다. [ex03의 main()](examples/src/ex03_check/__init__.py)에서 16문항을 순서대로 넘기는 `for`문을 찾는다. 이어서 같은 파일의 `run_case(board, case)`에서 모델에 보내는 `query`와 채점에 사용하는 `calls`를 구분한다.
2. 첫 문항은 “0번 LED를 켜 주세요”다. 시작 LED `[0, 64, 128, 255]`에 기대 호출 `turn_on(index=0)`을 적용하면 `[255, 64, 128, 255]`가 된다. 터미널에서 이 값과 **관측 LED**를 대조하고, **모델 제안**도 **기대 호출**과 일치하는지 확인한다. 같은 밝기를 `set_brightness(index=0, value=255)`로 만들었다면 함수 선택과 완전 일치에서 틀리고 제어 성공도 거짓이다.
3. 온습도 문항은 센서의 기대값과 관측값을 비교한다. 무호출 문항은 기대 호출 `[]`에 대해 모델이 어떤 제안을 했는지 확인한다. 오류가 있으면 이유를 적는다. `.env`를 `WLENO_HTTP_PORT=8080`으로 바꾸고 `uv run ex02`에서 같은 문장을 다시 입력해 포트 인자를 포함한 제안과 평가 때 받은 제안을 비교한다.
4. [report.py](examples/src/ex03_check/report.py)의 요약과 문항별 출력 한 건을 연결해 설명한다. 같은 평가를 다시 실행해 결과를 비교한다. 예열은 집계에서 제외하며 추론 시간은 모델 호출 구간에서 잰다.

## 막혔을 때

| 증상 | 확인 순서 |
|---|---|
| 공용 라이브러리를 찾지 못함 | 인터넷 연결, `pyproject.toml`의 `wleno==0.1.0`, `uv sync --locked` 설치 결과 |
| 명령을 찾지 못함 | `pyproject.toml`이 있는 위치, scripts 연결, `uv sync --locked` |
| TCP 연결 실패 | 터미널 A 실행 상태, 127.0.0.1:8266 |
| 상태 페이지 접속 실패 | WlEno의 HTTP 포트와 브라우저 주소를 대조한다. 8081 실습은 `http://127.0.0.1:8081/state`다. |
| LED가 모두 꺼짐 | 새 연결·해제 여부, 종료 전 상태를 읽었는지 |
| 모델 호출 실패 | Ollama 실행 상태와 `ollama list`, 모델 이름 |
| 답은 성공인데 상태가 다름 | 제안·인수·검증·응답·실제 상태 순서로 대조 |
