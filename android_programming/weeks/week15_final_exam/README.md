# 15주차: 내 방 제어 기말 실기와 과제 제출

이번 주에는 새 기능을 배우지 않는다. 11~13주에 만든 제어 화면 기능을 한 문제씩으로 정리한 [문제 은행](examples/README.md)으로 연습하고(1일차), 같은 문제를 값만 바꾼 기말 실기를 본다(2일차). 문제 은행은 14주차 2일차에 공개한다. 과제 최종 제출도 이번 주에 하며 기말 실기와 따로 평가한다.

은행 문제는 수업에서 한 실습을 다시 하는 수준이다. 문제마다 힌트가 있고, 해답 대신 확인할 것이 있다. 앱과 WlEno 창에서 그 항목을 하나씩 맞춰 보면 스스로 맞았는지 안다.

## 학습 목표

- 은행 문제 하나를 읽고 할 일·확인할 것·힌트·이 문제의 값·설명 물음을 구분한다. 시험에서는 "이 문제의 값" 표의 값만 바뀐다.
- 시작 코드의 TODO를 채워 제어 버튼, 조명 명령, 온습도 표시, 호출 이력을 동작시킨다.
- 버튼 클릭 → 명령 → 응답 → 표시, 외부 입력 → 이벤트 → 표시의 순서를 자기 말로 설명한다.
- 기말 답안(코드·캡처·설명)과 과제 최종 제출물을 공지대로 낸다.

## 이번 주 결과물

```text
1일차  TODO 다섯 개를 채운 시작 코드와 문제별 캡처 — 연습용, 점수 없음
2일차  기말 실기 답안 — 고친 ControlActivity.kt(XML을 고쳤으면 그 파일)
       + 앱과 WlEno 창이 함께 보이는 캡처 + 설명 1~2문장
       과제 최종 제출 — 소스, 기능 캡처 3장, 실행 보고서(14주차 과제 안내)
```

기말 실기는 20점이며 기준은 [채점표](rubric.md)에 있다. 과제 최종 제출은 [14주차 과제 채점표](../week14_room_control_project/rubric.md)로 따로 평가한다.

## 2일 수업 흐름

| 일차 | 설명·안내 30분 | 60분 | 결과 |
|---|---|---|---|
| 1일차 | 문제 은행과 시험(같은 문제·값만 바뀜·해답 비공개), 문제 읽는 법, 시작 코드와 TODO 위치, 확인하는 법, 채점표 | 연습: TODO 1부터 5까지 → 문제마다 실행 → 확인할 것 → 캡처 | 연습 프로젝트와 캡처 |
| 2일차 | 연습에서 막힌 곳, 시험 규칙, 답안에 넣을 것, PC와 WlEno 연결 점검, 과제 제출 확인 | 기말 실기: 공지한 시간 안에 값만 바꾼 문제를 풀고 답안 제출 | 기말 답안, 과제 최종 제출 |

분 단위 순서는 [실습지](lab.md)에 있다. 2일차 60분 가운데 공지한 시간이 평가 시간이다.

## 준비

- 11~13주에 쓴 `RoomControl` 프로젝트(package `com.example.roomcontrol`)와 공통 [WlEno AAR](../../../tools/wleno/android/README.md). 프로젝트가 없으면 [예제 위치 표](examples/README.md#프로젝트에-넣을-위치)대로 새 Empty Views Activity를 만든다.
- PC의 WlEno(`tools/wleno`에서 `python main.py`)와 에뮬레이터. WlEno와 같은 PC의 에뮬레이터는 `10.0.2.2:8266`이다. 다른 PC의 에뮬레이터나 실기기는 [주소와 방화벽 조건](../../iot_sim/lab.md#2-앱에-넣을-주소-결정)을 확인한다.
- 다시 읽어 둘 것: 11주 연결과 제어 화면, 12주 조명 선택·밝기, 13주 온습도와 호출 이력.
- 채점 기준을 미리 읽는다: [채점표](rubric.md) · [시험 운영 안내](exam_structure.md)

실제 보드, 연락처 접근, 블루투스 권한, UDP 검색은 평가 조건이 아니다.

## 이번 주 범위

시험은 11~13주 제어 화면에서만 낸다. 은행 문제는 다섯 개이며 모두 [시작 코드](examples/starter/)의 `ControlActivity.kt` TODO 하나씩이다. 연결 화면(`MainActivity`), 공통 AAR, 소켓·UDP 검색은 제공 코드이며 출제하지 않는다.

| 범위 | 은행 문제 | 수업에서 한 것 | 권장 |
|---|---|---|---:|
| 11·13주 | [b01_ready_buttons](examples/b01_ready_buttons/) 연결 상태와 제어 버튼 | `connectionState.collect`, `isEnabled`, 다시 연결 안내 | 8분 |
| 11·12주 | [b02_lamp_buttons](examples/b02_lamp_buttons/) 선택한 조명 켜기·끄기 | `RadioButton`, `on 번호`·`off 번호` | 10분 |
| 12주 | [b03_brightness_all_off](examples/b03_brightness_all_off/) 밝기 적용과 방 조명 모두 끄기 | `SeekBar.progress`, `pwm`, `off -1` | 8분 |
| 13주 | [b04_room_climate](examples/b04_room_climate/) 실내 온습도 표시 | `dht11`, `value` 문자열과 `JSONArray` | 12분 |
| 13주 | [b05_call_history](examples/b05_call_history/) 호출 이력 | 입력 이벤트, `JSONObject`, 최근 20줄 | 12분 |

범위 밖: 연결 화면과 통신 코드, 센서 반복 읽기, 자동 재연결, 데이터베이스, BLE. 범위 밖 기능을 써도 가점은 없다.

## 수업 자료

[슬라이드](slides.md) · [영문 슬라이드](slides_en.md) · [따라하기](walkthrough.md) · [실습지](lab.md) · [문제 은행](examples/README.md) · [시험 운영 안내](exam_structure.md) · [기말 채점표](rubric.md)

과제 최종 제출 기준은 [14주차 과제 안내](../week14_room_control_project/project_brief.md)와 [과제 채점표](../week14_room_control_project/rubric.md)를 따른다. 이전 시험 자료는 [특강](../../specials/legacy_week15_final_exam/README.md)에 보존한다.

## 완료 기준

- [ ] 1일차: 다섯 문제의 "확인할 것"을 스스로 맞춰 봤고, 맞추지 못한 항목이 무엇인지 안다.
- [ ] 1일차: 각 문제의 설명 물음에 힌트를 가리고 한 문장씩 답할 수 있다.
- [ ] 2일차: 공지한 시간 안에 문제를 풀고 코드·캡처·설명을 공지한 곳에 냈다.
- [ ] 과제 최종 제출물을 공지한 마감에 냈다.
