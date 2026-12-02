# 10주차 2교시 · Ollama 도구 호출

[실습지](../../lab.md)의 2교시를 따른다. 설명·시연 20분 뒤 실습 30분, 휴식 10분이다. 실행 위치는 이 폴더의 상위 `examples/`다. 교시마다 프로젝트나 자료를 복사하지 않는다.

```powershell
uv run ex02
```

시뮬레이터를 별도 터미널에서 켜 둔다. [ex02의 main()](../src/ex02_tools/__init__.py)에서 `input()`, `message.get("tool_calls", [])`, `board.execute(calls)`를 순서대로 찾는다. 실행하면서 각 줄을 터미널 출력과 짝지어 보면 모델의 제안을 받은 시점과 LED가 바뀐 시점을 구분할 수 있다.

### Ollama에 보내는 도구 명세

[ask_ollama()](../src/shared/__init__.py)는 매 입력마다 `POST /api/chat`으로 현재 문장과 네 도구의 명세를 보낸다. 예를 들어 `turn_on`의 명세에는 필요한 인자 이름 `index`와 허용 범위(정수 0~3)가 있다. 모델은 이 설명을 읽고 어떤 도구를 어떤 인자로 호출할지 고른다.

보드에 연결하기 전에도 이 단계만 실험할 수 있다. VS Code REST Client에서 [ollama.http](../src/ex02_tools/ollama.http)를 열고 **Send Request**로 첫 요청부터 차례로 보낸다. 두 번째 요청은 도구를 `turn_on` 하나만 제공한다. 입력 문장의 LED 번호를 0에서 2로 바꿔 다시 보낸다. 두 응답의 `message.tool_calls[0].function`을 비교해 함수 이름과 인자 중 무엇이 바뀌었는지 확인한다. 두 요청 모두 이 단계에서는 LED가 그대로다. [Ollama 도구 호출 문서](https://docs.ollama.com/capabilities/tool-calling)

### 한 문장이 LED를 켜기까지

이제 `uv run ex02`의 `요청>`에 `0번 LED를 켜 줘`를 입력한다. 모든 LED가 꺼진 상태에서 시작한 출력 예다. Ollama 버전에 따라 호출 ID나 순번 필드도 표시된다.

```text
요청> 0번 LED를 켜 줘
tool_calls: [{"function": {"name": "turn_on", "arguments": {"index": 0}}}]
응답: [{'result': 'ok', 'ms': 'led(s) on'}]
LED: [255, 0, 0, 0]
```

- **tool_calls**는 모델이 제안한 호출 목록이다. [board_calls()](../src/shared/__init__.py)가 각 항목의 `function`에서 `name`과 `arguments`를 꺼낸다. 여기까지는 LED가 아직 꺼져 있다.
- **응답**은 `board.execute(calls)`가 호출 목록 전체를 검증하고 TCP로 `on 0`을 보낸 뒤 받은 시뮬레이터의 답이다. 센서 값을 읽는 호출에서는 이 줄에 측정값이 나온다.
- **LED**는 `board.state()["leds"]`가 HTTP `GET /state`로 다시 읽은 밝기다. 첫 번째 값 `255`는 0번 LED가 최대 밝기라는 뜻이다.

이 예제에서는 보드 결과를 터미널에 표시하면 한 요청이 끝난다. 센서 측정값을 모델이 문장으로 설명하게 하려면 같은 대화에 도구 실행 결과를 `role: "tool"` 메시지로 추가해 Ollama를 한 번 더 호출한다.

이어서 `온도를 30도로 바꿔 줘`를 입력해 본다. 모델에 제공한 도구로는 온도를 읽을 수만 있으므로 기대하는 호출 목록은 `[]`다. 호출이 없으면 `main()`은 보드 실행을 건너뛰고 LED 상태를 읽는다. 요청마다 모델은 현재 문장만 받으며, 보드에는 앞에서 설정한 밝기가 남아 있다. `/bye`로 종료한다.
