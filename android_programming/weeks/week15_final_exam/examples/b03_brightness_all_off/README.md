[15주 문제 은행](../README.md) · [실습 페이지](https://github.com/gbox3d/teaching_repo/tree/main/android_programming/weeks/week15_final_exam)

# b03_brightness_all_off — 밝기 적용과 방 조명 모두 끄기

출처: [12주차 실습](../../../week12_lighting_control/lab.md) 2일차 · 권장 8분 · 시작 코드 TODO 3

선택한 조명에 밝기 막대의 값을 적용하고, 버튼 하나로 방의 조명을 모두 끈다. 12주차의 공부 준비와 외출 장면이다.

## 할 일

1. TODO 3a: `pwmButton`을 누르면 `pwm 번호 밝기`를 기존 `send`로 보낸다. 번호는 `selectedLamp()`, 밝기는 `binding.brightnessBar.progress`다.
2. TODO 3b: `allOffButton`을 누르면 `off -1`을 보낸다.
3. 캡처 두 장. 책상 조명에 밝기 255를 적용한 화면(앱의 `보냄: pwm 0 255`와 WlEno의 LED 0), [방 조명 모두 끄기] 뒤 모든 LED가 꺼진 화면.

연습에서는 TODO 1과 TODO 2a를 먼저 채운다. `selectedLamp()`가 비어 있으면 늘 `0`을 돌려준다.

## 확인할 것

- [ ] 책상 조명을 선택하고 막대를 오른쪽 끝으로 옮긴 뒤 [밝기 적용]을 누르면 `보냄: pwm 0 255`가 보이고 WlEno의 LED 0 밝기가 255다.
- [ ] 막대를 옮기기만 하면 명령이 가지 않는다. [밝기 적용]을 눌러야 보낸다.
- [ ] 침대 조명을 선택하고 적용하면 LED 1만 바뀐다.
- [ ] [방 조명 모두 끄기]를 누르면 `보냄: off -1`이 보이고 선택과 관계없이 모든 LED가 꺼진다.
- [ ] 빨간 줄 없이 실행된다.

## 힌트

- `binding.brightnessBar.progress`는 막대의 지금 값이다. 리스너 안에서 읽어야 누른 순간의 값이 들어간다.
- 명령 하나에 값 두 개를 넣는다. `"pwm ${selectedLamp()} ${binding.brightnessBar.progress}"`처럼 `${}`를 두 번 쓴다.
- `off -1`의 `-1`은 LED 번호가 아니라 모든 LED를 뜻한다. 그래서 선택한 조명을 읽지 않는다.
- WlEno의 밝기는 정수 0~255다. 막대의 `max`를 255보다 크게 바꾸면 255를 넘는 값을 보낼 때 오류 응답이 온다.

## 이 문제의 값

| 값 | 이 문제에서 |
|---|---|
| 밝기 막대 id / 최댓값 / 시작 값 | `brightnessBar` / `255` / `128` |
| 적용 버튼 id / 글자 | `pwmButton` / `밝기 적용` |
| 모두 끄기 버튼 id / 글자 | `allOffButton` / `방 조명 모두 끄기` |
| 확인 때 조명 / 밝기 | 책상 조명 / `255` |

## 설명 물음(시험에서 1~2문장)

- `pwm 0 128`의 두 숫자는 각각 무엇인가?
- 막대를 움직일 때가 아니라 [밝기 적용]을 누를 때 명령이 가는 이유는 무엇인가?

시험에서는 같은 문제를 "이 문제의 값" 표의 값만 바꿔서 낸다. 문장·할 일·확인하는 방법은 그대로다. 답안에는 고친 코드(`ControlActivity.kt`, XML을 고쳤으면 그 파일), 앱과 WlEno 창이 함께 보이는 캡처, 설명 물음의 답 1~2문장을 낸다.
