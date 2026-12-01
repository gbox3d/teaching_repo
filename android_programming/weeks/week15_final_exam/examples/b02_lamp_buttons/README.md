[15주 문제 은행](../README.md) · [실습 페이지](https://github.com/gbox3d/teaching_repo/tree/main/android_programming/weeks/week15_final_exam)

# b02_lamp_buttons — 선택한 조명 켜기·끄기

출처: [11주차 실습](../../../week11_lan_connection/lab.md) 2일차, [12주차 실습](../../../week12_lighting_control/lab.md) 1일차 · 권장 10분 · 시작 코드 TODO 2

책상 조명과 침대 조명 가운데 선택한 조명 하나만 켜고 끈다. 11주차의 LED 0 켜기·끄기와 12주차의 조명 선택을 함께 쓴다.

## 할 일

1. TODO 2a: `selectedLamp()`가 `deskRadio`를 선택했으면 `0`, 아니면 `1`을 돌려주게 한다.
2. TODO 2b·2c: `onButton`을 누르면 `on 번호`, `offButton`을 누르면 `off 번호`를 기존 `send`로 보낸다. 번호는 `selectedLamp()`로 얻는다.
3. 캡처 한 장. 침대 조명을 선택해 켠 뒤 앱의 `보냄: on 1`과 WlEno의 켜진 LED 1이 함께 보이는 화면.

## 확인할 것

- [ ] 책상 조명을 선택하고 [조명 켜기]를 누르면 `보냄: on 0`이 보이고 WlEno의 LED 0이 켜진다.
- [ ] 침대 조명을 선택하고 [조명 켜기]를 누르면 LED 1만 켜지고 LED 0은 그대로다.
- [ ] [조명 끄기]는 선택한 조명만 끈다.
- [ ] 응답을 받으면 결과 글자가 `요청 완료`로 바뀐다.
- [ ] 빨간 줄 없이 실행된다.

## 힌트

- 버튼이 꺼져 있어 누를 수 없으면 [b01](../b01_ready_buttons/)의 TODO 1부터 채운다.
- `binding.deskRadio.isChecked`는 책상 조명을 선택했으면 `true`다. `return if (…) 0 else 1`처럼 한 줄로 쓸 수 있다.
- 명령은 문자열 템플릿으로 만든다. `send("on ${selectedLamp()}")`처럼 `${}` 안에서 함수를 부를 수 있다. 줄바꿈은 공통 클라이언트가 붙이므로 넣지 않는다.
- 선택은 버튼을 누르는 순간 읽는다. 리스너 밖에서 번호를 한 번만 읽어 두면 선택을 바꿔도 같은 조명이 움직인다.

## 이 문제의 값

| 값 | 이 문제에서 |
|---|---|
| 조명 이름 · LED 번호 | 책상 조명 · `0`, 침대 조명 · `1` |
| 선택 RadioButton id | `deskRadio`, `bedRadio` |
| 켜기 버튼 id / 글자 | `onButton` / `조명 켜기` |
| 끄기 버튼 id / 글자 | `offButton` / `조명 끄기` |
| 확인 때 켜는 조명 | 침대 조명 |

## 설명 물음(시험에서 1~2문장)

- `selectedLamp()`가 돌려주는 숫자는 WlEno 창의 무엇과 대응하는가?
- [조명 켜기]를 눌렀을 때 보낼 명령 문자열은 언제 만들어지는가?

시험에서는 같은 문제를 "이 문제의 값" 표의 값만 바꿔서 낸다. 문장·할 일·확인하는 방법은 그대로다. 답안에는 고친 코드(`ControlActivity.kt`, XML을 고쳤으면 그 파일), 앱과 WlEno 창이 함께 보이는 캡처, 설명 물음의 답 1~2문장을 낸다.
