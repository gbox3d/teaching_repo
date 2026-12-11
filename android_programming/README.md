# 모바일프로그래밍 공용 교재

Kotlin과 Android 화면 구성을 배우고, 11주차부터 새 앱 **RoomControl(내 방 제어)**을 만든다. 연결 화면에서 PC의 WlEno 시뮬레이터에 접속한 뒤, 제어 화면에서 조명과 실내 온습도를 다룬다.

1~10주차 교재는 기존 구성을 유지한다. 11주차는 새 Empty Views Activity 프로젝트로 시작하며 이전 앱의 화면과 코드를 가져오지 않는다. 학생은 AAR 한 개를 `app/libs/`에 그대로 넣고 Gradle Sync를 실행한다. PC의 WlEno를 실행하고 주소를 입력해 1일차에는 `준비됨`, 2일차에는 제어 화면과 LED 0의 켜기·끄기를 확인한다. ZIP이나 통신 소스 복사는 필요하지 않다.

## 11주차 이후 학습 흐름

| 주차 | 학생이 완성할 동작 |
|---|---|
| 11 | 주소 입력 → 연결 성공 → 제어 화면 → 책상 조명 켜기·끄기 |
| 12 | 조명 선택, 밝기 조절, 처리 결과 표시 |
| 13 | 실내 온습도 읽기, 호출 버튼 입력 표시 |
| 14 | 과제 지침과 계획안 발표 |
| 15 | 서술형 문제은행으로 복습한 뒤 기말고사, 과제 최종 제출 |

통신은 LAN 위의 TCP·UDP를 사용한다. Wi-Fi는 LAN 접속 방법 중 하나이며 PC의 유선 LAN도 사용할 수 있다. 기본 실습은 같은 PC의 Android 에뮬레이터와 시뮬레이터로 진행한다. TCP 직접 연결이 필수이고 UDP 자동 검색은 보충이다. WlEno와 같은 PC의 에뮬레이터는 `10.0.2.2:8266`, 다른 PC의 에뮬레이터와 실기기는 `WlEno 실행 PC의 LAN IPv4:8266`을 사용한다. [주소와 방화벽 조건](iot_sim/lab.md#2-앱에-넣을-주소-결정)을 확인한다.

## 수업 자료

- [전체 주차 색인](weeks/README.md)
- [강의 영상 재생목록 (YouTube)](https://www.youtube.com/playlist?list=PLVDfbBTqjGLs)
- [11주차: LAN 연결과 제어 화면](weeks/week11_lan_connection/README.md)
- [공통 라이브러리 AAR 설치와 새 프로젝트 설정](../tools/wleno/android/README.md)
- [WlEno 설치·실행](../tools/wleno/README.md)
- [수업 전 연결 점검](iot_sim/lab.md)
- [조교 설치 안내](ta_setup_guide.md)

각 주차는 README, 한국어·영어 슬라이드, 따라하기, 실습지, 예제로 구성한다. 예제의 형태(날짜별 완성본, 1주 문법 예제, 8주 문제 은행, 14·15주는 없음)는 [주차 폴더 구성](weeks/README.md#주차-폴더-구성)을 따른다. 11~15주차의 패키지는 `com.example.roomcontrol`이다.

## 선택 특강

[SmartIO 특강](specials/smartio_ble_workshop/README.md)은 연락처 읽기와 BLE 입출력을 90분에 다룬다. [완성 예제](specials/smartio_ble_workshop/examples/README.md) 하나로 장치 연결부터 제어와 재연결까지 실습한다. [LinearLayout UI 특강](specials/ui_linear_layout/README.md)은 Android Studio와 에뮬레이터로 화면을 구성하는 별도의 선택 수업이다.

## 수업 운영

15주, 주 2회 90분을 기준으로 한다. 일반 수업은 설명·시연 30분과 실습 60분으로 구성한다. 8주 중간고사, 14주 2일차 계획안 발표, 15주 서술형 기말고사·과제 제출은 유지한다.

학교명·분반·시험 일시·마감·LMS 정보는 학교별 자료에서 관리한다. 정규 11~15주차는 `targetSdk 36`을 기준으로 하며 빌드 설정은 [공통 코드 안내](../tools/wleno/android/README.md)를 따른다. 그 밖의 학기별 환경은 [기준표](../environment_baseline_template.md)에 기록한다.
