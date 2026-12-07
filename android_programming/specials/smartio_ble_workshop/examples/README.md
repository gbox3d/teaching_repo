# SmartIO 완성 예제

Android Studio에서 이 폴더를 열고 `app`을 실행한다. Gradle이 Android SDK 36.1 설치를 안내하면 SDK Manager에서 설치한다. Gradle JDK는 17 이상을 쓴다.

앱은 Fake 모드로 시작한다. 에뮬레이터에서 [검색]을 누르면 가상 장치가 나온다. 연락처를 읽는 실습에는 연습용 연락처를 추가하고 [연락처 보기]에서 권한을 허용한다.

| 역할 | 소스 |
|---|---|
| 연락처 이름 조회 | [ContactsReader.kt](app/src/main/java/com/example/smartio/ContactsReader.kt) |
| 목록 갱신, 연결 상태, 마지막 주소 저장과 재연결 | [MainActivity.kt](app/src/main/java/com/example/smartio/MainActivity.kt) |
| LED 명령, JSON 응답, 온습도 입력 이력 | [ControlActivity.kt](app/src/main/java/com/example/smartio/ControlActivity.kt) |
| 가상 장치, 모의 응답과 입력 이벤트 | [FakeBleunoClient.kt](app/src/main/java/com/example/smartio/bleuno/FakeBleunoClient.kt) |
| 실제 BLE 보드의 권한과 GATT | [PermissionHelper.kt](app/src/main/java/com/example/smartio/bleuno/PermissionHelper.kt) · [RealBleunoClient.kt](app/src/main/java/com/example/smartio/bleuno/RealBleunoClient.kt) |

터미널에서 빌드하려면 이 폴더에서 Windows는 `.\gradlew.bat :app:assembleDebug`, macOS·Linux는 `sh ./gradlew :app:assembleDebug`를 실행한다.

[특강 진행과 종합 실습](../README.md)
