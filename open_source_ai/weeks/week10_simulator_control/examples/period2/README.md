# 10주차 2교시 · Ollama 도구 호출

[실습지](../../lab.md)의 2교시를 따른다. 설명·시연 20분 뒤 실습 30분, 휴식 10분이다. 두 터미널을 모두 `examples/`에서 연다. ZIP을 사용하면 압축을 푼 프로젝트 폴더에서 연다. 처음 한 번 다음 명령으로 2교시 설정 파일을 만든다.

```powershell
Copy-Item src/ex02_tools/.env.sample src/ex02_tools/.env
```

`src/ex02_tools/.env`의 예시 값은 `WLENO_HTTP_PORT=8081`이다. 다른 포트를 쓰려면 이 값과 아래 WlEno의 `--http` 값을 함께 바꾼다. Git에는 견본 `.env.sample`만 포함한다. 1교시의 시뮬레이터를 종료한 뒤 터미널 A에서 실행한다.

```powershell
uv run wleno --bind 127.0.0.1 --http 8081
```

터미널 B에서 `uv run ex02`를 실행하고 `요청>`에 `0번 LED를 켜 줘.`를 입력한다. `.env`가 없으면 ex02가 설정 안내를 출력하고 종료한다.

### 포트가 도구 인자가 되는 과정

1. [Ollama 요청](../src/shared/__init__.py)의 `messages`에서 역할을 구분한다. `system`에는 `.env`에서 읽은 WlEno 포트를, `user`에는 사용자의 명령을 넣는다. [tools_for_port()](../src/ex02_tools/wleno_http.py)는 네 함수의 `parameters.properties`에 필수 정수 `port`를 선언하고 `enum`을 설정한 포트 하나로 제한한다.
2. [ex02의 main()](../src/ex02_tools/__init__.py)에서 Ollama의 `tool_calls`를 읽는다. 위 문장의 기대 제안은 다음과 같다. 터미널에 출력된 실제 함수 이름, 번호, 포트를 비교한다.

   ```json
   {"name": "turn_on", "arguments": {"index": 0, "port": 8081}}
   ```

3. `execute_tools()`는 실행 전 호출 목록 전체를 검사한다. 포트가 빠지거나 설정값과 다르면 호출을 거부한다. 위 제안이 유효하면 `http://127.0.0.1:8081/leds`에 `{"indices":[0],"brightness":255}`를 POST한다. 이어서 같은 포트의 `GET /state`로 읽은 값이 `LED (HTTP 8081):` 뒤에 표시된다. `leds[0]`의 밝기가 255인지 확인한다. 이어서 `0번 LED를 꺼 줘.`를 입력한다. `turn_off(index=0, port=8081)` 제안을 받으면 Python이 자동으로 밝기 0을 전송한다. 출력의 첫 번째 값이 0인지 확인한다.
4. `온습도를 읽어 줘.`를 입력한다. `read_environment(port=8081)`은 같은 포트에서 `GET /state`로 온도와 습도를 읽는다. 이어서 지원하지 않는 센서 쓰기를 요청해 호출 목록을 비교한다. `/bye`로 종료한다.

### REST Client에서 제안과 실행 비교

WlEno와 Ollama를 켜 둔다. 터미널 B의 대화를 `/bye`로 마치고 `uv run ex02 --serve`를 실행한다. [실행기](../src/ex02_tools/server.py)는 `127.0.0.1:8765`에서 요청을 받아 Ollama(11434)에 도구 호출을 요청하고, 검증한 호출을 `.env`가 지정한 WlEno(예시 8081)에서 실행한다. 8765가 사용 중이면 `uv run ex02 --serve --port 8766`으로 실행하고 [ollama.http](../src/ex02_tools/ollama.http)의 `@runnerUrl`도 `http://127.0.0.1:8766`으로 바꾼다.

1. VS Code REST Client에서 `ollama.http`를 연다. 첫 요청의 JSON에서 `tools`의 `turn_on`·`turn_off`, `system`에 전달되는 `.env` 포트, `user`의 명령을 찾는다.
2. `user` 문장에 `0번 LED를 켜 줘.`를 넣고 `POST {{runnerUrl}}/api/chat` 위의 **Send Request**를 한 번 누른다. 응답에서 모델이 제안한 `tool_calls`, 실행 결과 `results`, 실제 밝기 `state.leds[0]`을 확인한다. 켜기에 성공하면 밝기는 255다.
3. `user` 문장만 `0번 LED를 꺼 줘.`로 바꾸고 같은 요청을 한 번 보낸다. `turn_off`와 밝기 0을 확인한다. WlEno 상태를 다시 읽으려면 두 번째 요청 `GET /state`를 보낸다. 실습을 마치면 `Ctrl+C`로 실행기를 종료한다. [Ollama 도구 호출 문서](https://docs.ollama.com/capabilities/tool-calling)
