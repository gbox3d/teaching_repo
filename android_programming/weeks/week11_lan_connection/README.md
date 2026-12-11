# 11주차: LAN 연결과 내 방 제어

이번 주에는 새 앱 `RoomControl`을 만든다. 주소를 입력하고 연결하면 제어 화면이 열린다. [조명 켜기]와 [조명 끄기]로 PC 시뮬레이터의 책상 조명(LED 0)을 조작한다.

이전 주차 프로젝트와 연결하지 않는다. 전화번호부·ContentProvider와 기존 BLE 예제는 [선택 특강](../../specials/README.md)에 보존했다.

## 강의 영상 바로가기

더빙 없이 영어·중국어(간체)·한국어 자막과 배경음악으로 만든 강의 영상이다. 재생 설정(CC)에서 자막 언어를 바꿀 수 있다.

- [1일차 — LAN 연결과 WlEno 시뮬레이터 준비 (YouTube)](https://youtu.be/nJDQc9hNaoU)
- [2일차 — 제어 화면 전환과 책상 조명(LED 0) (YouTube)](https://youtu.be/zSKZNc2bidE)
- [전체 재생목록 — 모바일프로그래밍 (Android) 강의 (YouTube)](https://www.youtube.com/playlist?list=PLVDfbBTqjGLs)

## 학습 목표

- 주소와 포트로 시뮬레이터에 연결한다.
- 연결에 성공한 뒤 제어 화면을 연다.
- 버튼에서 명령을 보내고 시뮬레이터의 LED 변화를 확인한다.

소켓·스레드·UDP 검색은 제공 코드다. 이번 주 학생이 만드는 부분은 연결 화면과 제어 버튼이다.

## 완성 화면

```text
내 방 제어                         내 방 제어
시뮬레이터 주소                     책상 조명 (LED 0)
[10.0.2.2:8266      ]               [조명 켜기] [조명 끄기]
[제어 시작]                        상태: 준비됨
상태: 연결 중                      보냄: on 0
                                   [연결 화면]
```

1일차에는 연결 화면에서 `준비됨`까지 확인한다. 2일차에는 연결 성공 후 제어 화면으로 이동하고 LED를 조작한다.

## 2일 수업 흐름

| 일차 | 설명·시연 30분 | 실습 60분 |
|---|---|---|
| 1일차 | 시뮬레이터 실행, LAN 주소와 포트, 연결 버튼 | 새 프로젝트와 연결 화면, 연결 성공·실패 확인 |
| 2일차 | 성공 후 화면 전환, 켜기·끄기 명령 | 제어 화면 구성, LED 0 조작, 재연결 |

## 준비

Android Studio의 Empty Views Activity로 `RoomControl`, 패키지 `com.example.roomcontrol`을 새로 만든다. [공통 코드 설치](../../../tools/wleno/android/README.md)를 따른다.

PC에서는 저장소의 `tools/wleno`로 이동해 `python main.py`를 실행한다. WlEno와 같은 PC의 에뮬레이터는 `10.0.2.2:8266`, 다른 PC의 에뮬레이터와 실기기는 `WlEno 실행 PC의 LAN IPv4:8266`을 입력한다. PC는 유선 LAN이나 Wi-Fi를 사용할 수 있다. [주소와 방화벽 조건](../../iot_sim/lab.md#2-앱에-넣을-주소-결정)을 확인한다.

## 수업 자료

- [슬라이드](slides.md) · [영문 슬라이드](slides_en.md)
- [단계별 따라하기](walkthrough.md)
- [실습지](lab.md)
- [예제 파일과 넣을 위치](examples/README.md)

## 완료 기준과 제출

연결 화면 캡처 한 장과 제어 화면·시뮬레이터 LED 0이 함께 보이는 캡처 한 장을 제출한다. `MainActivity.kt`, `ControlActivity.kt`, 두 화면 XML도 제출한다.

연결 성공 후 제어 화면이 열리고, 두 버튼으로 LED 0을 켰다 끌 수 있으면 이번 주 목표를 달성한 것이다. 실패했을 때 앱이 종료되지 않고 다시 연결할 수 있는지도 확인한다. 소켓 내부 구현, UDP 검색, 연락처와 BLE 권한은 평가하지 않는다.

다음 [12주차](../week12_lighting_control/README.md)는 같은 제어 화면에서 조명을 선택하고 밝기를 조절한다.
