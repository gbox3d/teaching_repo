[15주차 실습](../lab.md) · [따라하기](../walkthrough.md) · [실습 페이지](https://github.com/gbox3d/teaching_repo/tree/main/android_programming/weeks/week15_final_exam)

# 15주차 문제 은행 — 11~13주 RoomControl

11~13주 실습에서 만든 제어 화면 기능을 한 문제씩으로 정리했다. 다섯 문제는 모두 [시작 코드](starter/)의 `ControlActivity.kt`에 있는 TODO 하나씩이다. 연결 화면(`MainActivity`), 공통 AAR, 소켓·UDP 검색은 제공 코드이며 출제하지 않는다.

- 은행은 14주차 2일차에 공개한다. 15주차 1일차에 연습하고 2일차 기말 실기에서는 이 은행의 문제를 골라 값만 바꿔 2~4문제를 낸다. 문장·할 일·확인하는 방법은 같고 "이 문제의 값" 표의 값(글자·id·숫자·LED 번호)만 바뀐다.
- 시험 문제의 해답은 공개하지 않는다. 문제의 "확인할 것"이 모두 맞으면 된 것이다. 막히면 힌트를 읽고, 그래도 막히면 출처 주차의 실습지와 [13주차 2일차 예제](../../week13_sensors_events/examples/day2/)를 본다. 시험의 설명 물음은 힌트에 있는 내용이다.
- 시험 시작 코드는 시험 때 배부한다. 출제하지 않은 TODO는 채워진 상태로 받는다.

| TODO | 문제 | 출처 | 수업에서 한 것 | 권장 |
|---|---|---|---|---:|
| 1 | [b01_ready_buttons](b01_ready_buttons/) 연결 상태와 제어 버튼 | 11주 2일차·13주 2일차 | `connectionState.collect`, `isEnabled`, 다시 연결 안내 | 8분 |
| 2a~2c | [b02_lamp_buttons](b02_lamp_buttons/) 선택한 조명 켜기·끄기 | 11주 2일차·12주 1일차 | `RadioButton.isChecked`, `on 번호`·`off 번호` | 10분 |
| 3a·3b | [b03_brightness_all_off](b03_brightness_all_off/) 밝기 적용과 방 조명 모두 끄기 | 12주 2일차 | `SeekBar.progress`, `pwm 번호 밝기`, `off -1` | 8분 |
| 4a·4b | [b04_room_climate](b04_room_climate/) 실내 온습도 표시 | 13주 1일차 | `dht11`, `value` 문자열 → `JSONArray` | 12분 |
| 5 | [b05_call_history](b05_call_history/) 호출 이력 | 13주 2일차 | 입력 이벤트, `JSONObject`, 최근 20줄 | 12분 |

연습에서는 TODO 1부터 푼다. 시작 코드의 제어 버튼은 XML에서 꺼진 채 시작하므로 TODO 1을 채워야 다른 버튼을 누를 수 있다. TODO 2a의 `selectedLamp()`는 TODO 3a에서도 쓴다.

## 프로젝트에 넣을 위치

프로젝트는 `RoomControl`, package는 `com.example.roomcontrol`이다. [공통 설정](../../../../tools/wleno/android/README.md)에 맞춰 Empty Views Activity, ViewBinding, compileSdk·targetSdk 36을 사용한다. 11주차부터 쓰던 프로젝트가 있으면 폴더째 복사한 사본(예: `RoomControl_practice`)을 Android Studio에서 열고 사본의 같은 이름 파일을 교체한다. 원래 프로젝트는 15주차에 내는 과제이므로 덮어쓰지 않는다. AAR과 Gradle 설정은 사본에도 그대로 있다.

| 예제 파일 | 프로젝트 위치 |
|---|---|
| `wleno-android-0.1.0.aar` | `app/libs/wleno-android-0.1.0.aar` |
| `MainActivity.kt`, `ControlActivity.kt` | `app/src/main/java/com/example/roomcontrol/` |
| `activity_main.xml`, `activity_control.xml` | `app/src/main/res/layout/` |
| `strings.xml` | `app/src/main/res/values/` |
| `res/values/themes.xml` | `app/src/main/res/values/themes.xml` |
| `AndroidManifest.xml` | `app/src/main/AndroidManifest.xml` |

[wleno-android-0.1.0.aar](https://github.com/gbox3d/teaching_repo/releases/download/wleno-android-v0.1.0/wleno-android-0.1.0.aar) 파일 한 개를 압축을 풀지 않은 채 `app/libs/`에 넣는다. ZIP이나 공통 Kotlin 소스를 함께 넣지 않는다. 폴더가 없으면 만든다. `app/build.gradle.kts`의 기존 `dependencies` 블록에 다음 두 의존성 중 없는 항목만 추가하고 Gradle Sync를 실행한다.

```kotlin
dependencies {
    implementation(files("libs/wleno-android-0.1.0.aar"))
    implementation("org.jetbrains.kotlinx:kotlinx-coroutines-android:1.9.0")
}
```

시작 코드는 TODO를 비운 채로도 빌드되게 짰다. 쓰지 않는 import와 함수에 노란 경고가 보이는 것은 오류가 아니다.

## 실행

1. PC의 `tools/wleno`에서 `python main.py`를 실행한다.
2. 앱 연결 화면에 주소를 넣는다. 같은 PC의 에뮬레이터는 `10.0.2.2:8266`이다. 다른 PC의 에뮬레이터와 실기기는 [주소와 방화벽 조건](../../../iot_sim/lab.md#2-앱에-넣을-주소-결정)을 확인한다.
3. [제어 시작]을 눌러 제어 화면으로 이동한다.
4. 문제의 "확인할 것"을 앱과 WlEno 창에서 하나씩 맞춘다.

시뮬레이터 입력 이벤트는 `{"event":"input","index":0,"value":1,"sequence":1}`처럼 오고 `value`는 누를 때마다 0과 1을 번갈아 보낸다. `sequence`는 입력 순서 번호이며 앱에서 읽지 않는다. 온습도 응답의 `value`는 `"[24.5,40.0]"`처럼 배열을 담은 문자열이다.
