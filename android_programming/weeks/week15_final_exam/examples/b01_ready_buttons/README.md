[15주 문제 은행](../README.md) · [실습 페이지](https://github.com/gbox3d/teaching_repo/tree/main/android_programming/weeks/week15_final_exam)

# b01_ready_buttons — 연결 상태와 제어 버튼

출처: [11주차 실습](../../../week11_lan_connection/lab.md) 2일차, [13주차 실습](../../../week13_sensors_events/lab.md) 2일차 · 권장 8분 · 시작 코드 TODO 1

제어 화면에 연결 상태를 보이고, 준비됐을 때만 제어 버튼을 켠다. 연결이 끊기면 다시 연결하라는 안내를 보인다. 시작 코드의 제어 버튼 다섯 개는 XML에서 꺼진 채(`android:enabled="false"`) 시작하므로, 연습에서는 이 문제를 먼저 푼다.

## 할 일

1. [시작 코드](../starter/)를 넣은 `RoomControl`에서 `ControlActivity.kt`의 TODO 1을 찾는다. `client.connectionState.collect { state -> … }` 안이다.
2. `stateText`에 `상태: 준비됨`처럼 받은 상태를 붙여 보인다.
3. `state`가 `ConnState.READY`이면 `sensorButton`·`onButton`·`offButton`·`pwmButton`·`allOffButton` 다섯 버튼의 `isEnabled`를 `true`로, 아니면 `false`로 한다.
4. 준비 상태가 아니면 `resultText`에 `연결 화면에서 다시 연결하세요.`를 보인다.
5. 캡처 두 장. 연결 직후 버튼이 켜진 제어 화면, WlEno의 연결 끊기 뒤 버튼이 꺼지고 안내가 보이는 화면. 두 장 모두 WlEno 창이 함께 보이게 찍는다.

## 확인할 것

- [ ] 연결 화면에서 연결하면 제어 화면에 `상태: 준비됨`이 보이고 다섯 버튼을 누를 수 있다.
- [ ] WlEno에서 연결을 끊으면 `상태: 끊김`이 보이고 다섯 버튼이 꺼진다. 결과 글자는 `연결 화면에서 다시 연결하세요.`다.
- [ ] [연결 화면]으로 돌아가 다시 연결하면 버튼이 다시 켜진다.
- [ ] [연결 화면] 버튼은 연결 상태와 관계없이 누를 수 있다.
- [ ] 빨간 줄 없이 실행된다.

## 힌트

- `collect`의 블록은 연결 상태가 바뀔 때마다 실행된다. 버튼을 누를 때 실행되는 코드가 아니다.
- `val ready = state == ConnState.READY`로 한 번 비교해 두고, 다섯 버튼에 `binding.onButton.isEnabled = ready`처럼 같은 값을 넣는다.
- 상태 글자는 공통 라이브러리가 정한 한국어 문자열(`준비됨`, `끊김` 등)이다. 영어 이름을 따로 바꿀 필요가 없다.
- `if (!ready) binding.resultText.text = "…"`처럼 준비되지 않았을 때만 안내를 넣는다. 준비됐을 때 결과 글자를 지우지 않는다.

## 이 문제의 값

| 값 | 이 문제에서 |
|---|---|
| 상태 TextView id / 글자 꼴 | `stateText` / `상태: 상태값` |
| 켜고 끌 버튼 id | `sensorButton`, `onButton`, `offButton`, `pwmButton`, `allOffButton` |
| 준비되지 않았을 때 안내 TextView id / 글자 | `resultText` / `연결 화면에서 다시 연결하세요.` |
| 확인 때 끊는 방법 | WlEno의 연결 끊기 |

## 설명 물음(시험에서 1~2문장)

- `collect { state -> … }` 안의 코드는 언제 실행되는가?
- 연결이 끊긴 동안 제어 버튼을 꺼 두는 이유는 무엇인가?

시험에서는 같은 문제를 "이 문제의 값" 표의 값만 바꿔서 낸다. 문장·할 일·확인하는 방법은 그대로다. 답안에는 고친 코드(`ControlActivity.kt`, XML을 고쳤으면 그 파일), 앱과 WlEno 창이 함께 보이는 캡처, 설명 물음의 답 1~2문장을 낸다.
