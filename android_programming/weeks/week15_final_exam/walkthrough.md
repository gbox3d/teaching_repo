# 15주차 따라하기: 문제 은행 연습과 시험 날

## 1일차 문제 은행 연습

### 1. 시작 코드 넣기

`examples/starter`의 파일을 [예제 위치 표](examples/README.md#프로젝트에-넣을-위치)대로 `RoomControl`을 복사한 연습용 사본에 넣는다. 과제로 낼 원래 프로젝트는 덮어쓰지 않는다. 사본의 같은 이름 파일을 교체하고, `app/libs/wleno-android-0.1.0.aar`와 Gradle 의존성은 그대로 둔다. 시작 코드의 TODO는 모두 `ControlActivity.kt`에 있다.

PC의 `tools/wleno`에서 `python main.py`를 실행하고, 앱의 연결 화면에서 주소를 넣어 연결한다. 제어 화면은 열리지만 버튼이 모두 꺼져 있고 상태 글자도 바뀌지 않는다. 다음 단계에서 TODO 1을 채우면 버튼이 켜진다.

### 2. TODO 1: 연결 상태와 제어 버튼

[b01](examples/b01_ready_buttons/)을 연다. `client.connectionState.collect { state -> … }` 블록 안에서 `stateText`에 `상태: 준비됨`처럼 받은 상태를 붙여 보인다. `state == ConnState.READY`를 한 번 계산해 다섯 제어 버튼의 `isEnabled`에 넣고, 준비되지 않았으면 `resultText`에 다시 연결 안내를 보인다.

실행해 `상태: 준비됨`과 켜진 버튼을 확인한다. WlEno에서 연결을 끊어 `상태: 끊김`과 꺼진 버튼을 확인하고, [연결 화면]에서 다시 연결한다.

### 3. TODO 2: 선택한 조명 켜기·끄기

[b02](examples/b02_lamp_buttons/)를 연다. `selectedLamp()`가 `binding.deskRadio.isChecked`에 따라 `0` 또는 `1`을 돌려주게 고친다. 켜기 리스너에서 `on 번호`, 끄기 리스너에서 `off 번호`를 기존 `send`로 보낸다.

책상 조명과 침대 조명을 번갈아 선택해 켜고 끈다. 앱의 `보냄:` 줄과 WlEno의 LED 0·1을 함께 본다.

### 4. TODO 3: 밝기 적용과 모두 끄기

[b03](examples/b03_brightness_all_off/)을 연다. [밝기 적용]에서 `pwm 번호 밝기`를 보낸다. 밝기는 리스너 안에서 `binding.brightnessBar.progress`로 읽는다. [방 조명 모두 끄기]에서는 `off -1`을 보낸다.

공부 준비(책상 조명 최대 밝기, 침대 조명 끄기)와 외출(모두 끄기)을 차례로 재현한다.

### 5. TODO 4: 실내 온습도 표시

[b04](examples/b04_room_climate/)를 연다. [온습도 확인]에서 `dht11`을 보낸다. `showSensor`에서 `WlenoMessage.value(line)`을 `JSONArray`로 읽어 0번 온도, 1번 습도를 `sensorText`에 단위와 함께 보인다.

WlEno의 온도를 바꾸고, 앱 값이 그대로인 것을 본 뒤 [온습도 확인]을 다시 눌러 갱신을 확인한다.

### 6. TODO 5: 호출 이력

[b05](examples/b05_call_history/)를 연다. `showInput`에서 `JSONObject(line)`으로 `index`와 `value`를 읽어 `inputHistory`에 한 줄 더하고, 20줄이 넘으면 맨 앞 줄을 지운다. 이력은 `inputText`에, `호출 수신`은 `resultText`에 보인다.

WlEno의 [입력 버튼]을 두 번 눌러 두 줄을 확인하고, [온습도 확인]을 눌러도 이력이 늘지 않는지 본다.

### 7. 자기 점검과 비교

[실습지의 자기 점검](lab.md#자기-점검) 표를 채운다. 맞지 않는 줄이 있으면 그 문제의 힌트를 다시 읽는다. 그래도 다르면 [13주차 2일차 예제](../week13_sensors_events/examples/day2/ControlActivity.kt)의 같은 함수와 비교한다. 함수 전체를 덮어쓰기 전에 빠진 호출·값·표시 대상이 무엇인지 한 줄로 적는다.

마지막으로 문제마다 설명 물음에 힌트를 가리고 답해 본다.

## 2일차 시험 날

### 1. 시험 전 점검

설명 시간에 WlEno를 켜고 자기 `RoomControl`로 연결해 본다. 연결이 안 되면 바로 손을 든다. 시험 규칙과 제출 방법은 공지와 [시험 운영 안내](exam_structure.md)를 따른다. 시험은 오픈북이라 교재·검색·AI 도구를 쓸 수 있다.

### 2. 시작 코드 교체

시험 시작 코드를 받아 연습용 사본의 같은 이름 파일을 교체하고 실행한다. 출제한 문제의 TODO만 비어 있다. b01이 출제됐으면 제어 버튼이 꺼진 채 시작하므로 b01부터 풀고, b02가 출제됐으면 b03보다 먼저 `selectedLamp()`를 채운다.

### 3. 문제 풀기

문제를 읽고 "이 문제의 값"이 은행과 다른 곳을 표시한다. 버튼 글자나 막대 값처럼 XML에 있는 값이 바뀌었으면 `activity_control.xml`부터 고친다. 그다음 Kotlin TODO를 채우고 저장 → 실행 → 연결 → 확인할 것 → 캡처 → 설명 순서로 진행한다. 오래 막히면 다음 문제로 넘어간다.

### 4. 제출

문제마다 코드·캡처·설명이 있는지 확인하고 공지한 곳에 낸다. 캡처에는 앱과 WlEno 창이 함께 보여야 한다. 제출 직전에 한 번 더 실행해 확인한다.

### 5. 과제 최종 제출

기말 실기와 과제 최종 제출은 따로다. 과제는 [14주차 과제 안내](../week14_room_control_project/project_brief.md)의 소스·캡처·실행 보고서·시연 영상을 15주차 2일차에 낸다. 최종 시연 점수는 시연 영상으로 매긴다. 연습용 사본이 아니라 원래 프로젝트를 낸다.
