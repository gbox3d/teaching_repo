# 10주차 따라하기

준비와 실습 시간표는 [실습지](lab.md)를 따른다. [배포 ZIP](distribution/README.md)의 `week10-simulator-lab/` 또는 전체 checkout의 `open_source_ai/weeks/week10_simulator_control/examples/`에서 두 터미널을 연다. A는 시뮬레이터, B는 ex01~ex03 실행용이다.

## 준비 확인

프로젝트 폴더에서 `uv sync --locked`로 설치하고 터미널 A에서 `uv run wleno --bind 127.0.0.1`을 실행한다. ZIP과 checkout 모두 PyPI의 `wleno==0.1.0`을 사용하므로 첫 설치에는 인터넷 연결이 필요하다. 창 없이 확인할 때는 `--no-window`를 추가한다. ex01은 Ollama 없이 실행한다. ex02·ex03은 Ollama와 `qwen3.5:2b`를 준비한다. 브라우저에서는 `http://127.0.0.1:8080/state`를 연다.

## 1교시 · 수동 명령

`uv run ex01`을 실행한다. `on 0`, `pwm 1 128`, `off 0`, `sensor`를 차례로 입력한다. 종료는 `/bye`다. 매번 `/state`를 새로 고침한다. 빈 줄은 명령을 보내지 않아야 한다. 번호 4와 밝기 256을 요청했을 때 상태가 바뀌지 않는지 확인한다.

`ex01_manual`의 `from wleno.control import Board`와 입력을 네 제어 함수로 연결하는 부분을 읽는다. 연결 직후 `hello`와 중간 이벤트를 제외하는 이유를 설명한다. 종료 전에 상태를 기록하고 종료 뒤에도 LED 상태가 유지되는지 확인한다.

## 2교시 · 자연어 명령

1. 모델의 원본 응답을 먼저 보고 싶으면 VS Code의 REST Client에서 [ollama.http](examples/src/ex02_tools/ollama.http)를 연다. 연결 확인 후 `POST /api/chat` 위의 **Send Request**를 누른다. 응답의 `message.tool_calls`에서 `function.name`과 `function.arguments`를 찾고 시뮬레이터의 LED 상태를 확인한다. 여기까지는 모델에 질문만 보낸 상태다.
2. 터미널 B에서 `uv run ex02`를 실행하고 `Turn on LED 0.`을 입력한다. [ex02](examples/src/ex02_tools/__init__.py)에서 `board_calls()`가 모델의 제안에서 이름과 인자를 꺼내고 `board.execute(calls)`가 보드에 명령을 보내는 위치를 찾는다. 출력의 `응답:`을 읽고 `LED:`의 첫 번째 값이 255인지 확인한다.
3. `0번 LED를 켜 줘.`, `Set LED 1 brightness to 128.`, 온습도 읽기를 차례로 입력한다. 이어서 `Set the temperature to 30 degrees.`를 입력한다. 모델에 제공한 도구로는 온도를 읽을 수만 있다. 빈 호출 목록을 받았는지, 실제 상태가 어떻게 되었는지 적고 `/bye`로 끝낸다.

## 3교시 · 고정 평가

1. `uv run ex03`을 실행해 시작할 때 표시된 경로에서 `control_cases.json`을 연다. [ex03의 main()](examples/src/ex03_check/__init__.py)에서 16문항을 순서대로 넘기는 `for`문을 찾는다. 이어서 같은 파일의 `run_case(board, case)`에서 모델에 보내는 `query`와 채점에 사용하는 `calls`를 구분한다.
2. 첫 문항은 “0번 LED를 켜 주세요”다. 시작 LED `[0, 64, 128, 255]`에 기대 호출 `turn_on(index=0)`을 적용하면 `[255, 64, 128, 255]`가 된다. 터미널에서 이 값과 **관측 LED**를 대조하고, **모델 제안**도 **기대 호출**과 일치하는지 확인한다. 같은 밝기를 `set_brightness(index=0, value=255)`로 만들었다면 함수 선택과 완전 일치에서 틀리고 제어 성공도 거짓이다.
3. 온습도 문항은 센서의 기대값과 관측값을 비교한다. 무호출 문항은 기대 호출 `[]`에 대해 모델이 어떤 제안을 했는지 확인한다. 오류가 있으면 이유를 적고, 입력을 직접 재현할 때는 `uv run ex02`를 쓴다.
4. [report.py](examples/src/ex03_check/report.py)의 요약과 문항별 출력 한 건을 연결해 설명한다. 같은 평가를 다시 실행해 결과를 비교한다. 예열은 집계에서 제외하며 추론 시간은 모델 호출 구간에서 잰다.

## 막혔을 때

| 증상 | 확인 순서 |
|---|---|
| 공용 라이브러리를 찾지 못함 | 인터넷 연결, `pyproject.toml`의 `wleno==0.1.0`, `uv sync --locked` 설치 결과 |
| 명령을 찾지 못함 | `pyproject.toml`이 있는 위치, scripts 연결, `uv sync --locked` |
| TCP 연결 실패 | 터미널 A 실행 상태, 127.0.0.1:8266 |
| 상태 페이지 접속 실패 | 시뮬레이터 실행 상태, 127.0.0.1:8080/state |
| LED가 모두 꺼짐 | 새 연결·해제 여부, 종료 전 상태를 읽었는지 |
| 모델 호출 실패 | Ollama 실행 상태와 `ollama list`, 모델 이름 |
| 답은 성공인데 상태가 다름 | 제안·인수·검증·응답·실제 상태 순서로 대조 |
