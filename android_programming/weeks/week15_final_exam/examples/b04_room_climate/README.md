[15주 문제 은행](../README.md) · [실습 페이지](https://github.com/gbox3d/teaching_repo/tree/main/android_programming/weeks/week15_final_exam)

# b04_room_climate — 실내 온습도 표시

출처: [13주차 실습](../../../week13_sensors_events/lab.md) 1일차 · 권장 12분 · 시작 코드 TODO 4

[온습도 확인]을 누르면 `dht11`을 한 번 보내고, 받은 응답에서 온도와 습도를 꺼내 화면에 보인다.

## 할 일

1. TODO 4a: `sensorButton`을 누르면 `dht11`을 기존 `send`로 보낸다.
2. TODO 4b: `showSensor(line)`을 채운다. `WlenoMessage.value(line)`은 `"[24.5,40.0]"`처럼 배열을 담은 문자열이다. 이것을 `JSONArray`로 읽어 0번을 온도, 1번을 습도로 쓴다.
3. `sensorText`에 `실내 온도: 24.5 °C / 습도: 40.0 %` 꼴로 보인다.
4. 캡처 두 장. 처음 [온습도 확인] 뒤 앱과 WlEno의 값이 같은 화면, WlEno에서 온도를 바꾸고 다시 누른 뒤의 화면.

## 확인할 것

- [ ] [온습도 확인]을 누르면 `보냄: dht11`이 보이고 `sensorText`의 두 숫자가 WlEno 창의 온도·습도와 같다.
- [ ] 온도 뒤에 `°C`, 습도 뒤에 `%`가 붙는다.
- [ ] WlEno에서 온도를 바꿔도 앱 값은 그대로이고, [온습도 확인]을 다시 누르면 바뀐 값이 보인다.
- [ ] 조명 명령의 응답을 받아도 `sensorText`는 바뀌지 않는다.
- [ ] 빨간 줄 없이 실행된다.

## 힌트

- [온습도 확인]이 꺼져 있어 누를 수 없으면 [b01](../b01_ready_buttons/)의 TODO 1부터 채운다.
- `value`는 배열이 아니라 배열을 담은 문자열이다. `JSONArray(문자열)`로 한 번 더 읽어야 숫자를 꺼낼 수 있다.
- `WlenoMessage.value(line)`은 값이 없으면 `null`이다. `JSONArray(WlenoMessage.value(line) ?: return)`처럼 그때는 함수를 끝낸다.
- `values.getDouble(0)`이 온도, `values.getDouble(1)`이 습도다. 문자열 템플릿으로 단위를 붙인다.
- `showSensor`는 `result`가 `ok`이고 `value`가 있는 응답일 때만 불린다. 조명 응답에는 `value`가 없다.
- 형식이 다른 응답에서 생긴 예외는 `onMessage`의 `catch`가 받아 `응답 형식을 확인하세요.`를 보인다.

## 이 문제의 값

| 값 | 이 문제에서 |
|---|---|
| 요청 버튼 id / 글자 | `sensorButton` / `온습도 확인` |
| 표시 TextView id / 처음 글자 | `sensorText` / `실내 온습도: 확인 전` |
| 표시 꼴 | `실내 온도: 온도 °C / 습도: 습도 %` |
| 확인 때 WlEno에서 바꿀 값 | 온도 |

## 설명 물음(시험에서 1~2문장)

- 응답의 `value`를 `JSONArray`로 한 번 더 읽어야 하는 이유는 무엇인가?
- WlEno에서 온도를 바꿔도 앱 값이 바로 바뀌지 않는 이유는 무엇인가?

시험에서는 같은 문제를 "이 문제의 값" 표의 값만 바꿔서 낸다. 문장·할 일·확인하는 방법은 그대로다. 답안에는 고친 코드(`ControlActivity.kt`, XML을 고쳤으면 그 파일), 앱과 WlEno 창이 함께 보이는 캡처, 설명 물음의 답 1~2문장을 낸다.
