# UI 특강 — LinearLayout 블록 10개와 응용 예제 3개

시뮬레이터나 실습 장비 없이 Android Studio와 에뮬레이터만으로 하는 3시간 특강이다.
스크롤되는 화면 하나에 LinearLayout 속성을 하나씩 보여 주는 블록 10개를 차례로 쌓고, 부가 끝날 때마다 그 부의 블록을 모아 응용 예제를 하나씩 만든다.
고치는 파일은 `activity_main.xml` 하나다. `MainActivity.kt`는 템플릿 그대로 둔다.

## 강의 영상 바로가기

더빙 없이 영어·중국어(간체)·한국어 자막과 배경음악으로 만든 특강 영상이다. 재생 설정(CC)에서 자막 언어를 바꿀 수 있다.

- [특강 — LinearLayout 블록 10개와 응용 예제 3개 (YouTube)](https://youtu.be/CHkbkyBNlVs)
- [전체 재생목록 — 모바일프로그래밍 (Android) 강의 (YouTube)](https://www.youtube.com/playlist?list=PLVDfbBTqjGLs)

## 결과물

```text
스크롤 화면 하나 (위에서 아래로)
├── 1부  쌓기, 크기, 여백
│   ├── 1. 가로로 쌓기와 크기
│   ├── 2. 세로로 쌓기와 match_parent
│   ├── 3. padding과 margin
│   └── 예제 1. 로그인 화면
├── 2부  weight, gravity
│   ├── 4. weight로 나누기
│   ├── 5. 0dp와 wrap_content의 차이
│   ├── 6. 세로 weight와 weightSum
│   ├── 7. gravity
│   ├── 8. layout_gravity
│   └── 예제 2. 계산기 숫자판
└── 3부  visibility, 중첩
    ├── 9. visibility: invisible과 gone
    ├── 10. LinearLayout 안에 LinearLayout
    └── 예제 3. 프로필 카드 목록
```

블록마다 소스를 보며 설명을 듣고, 입력해서 실행하고, 속성 하나를 바꿔 본다. 예제의 버튼과 입력칸은 화면만 만들며, 눌러도 아무 일도 하지 않는다.

## 학습 목표

1. `orientation`으로 View를 가로나 세로로 쌓고, `match_parent`·`wrap_content`·고정 `dp`로 크기를 정한다. 글자 크기는 `sp`로 쓴다.
2. `padding`(테두리 안쪽 여백)과 `layout_margin`(테두리 바깥 여백)을 구분한다.
3. 쌓는 방향의 크기를 `0dp`로 두고 `layout_weight`로 남는 공간을 비율대로 나눈다. `wrap_content`에 weight를 주면 결과가 왜 다른지 설명한다.
4. `gravity`(내 안의 내용 위치)와 `layout_gravity`(부모 안에서 내 위치)를 구분하고, `layout_gravity`가 쌓는 방향과 다른 방향에만 듣는 이유를 설명한다.
5. `invisible`과 `gone`의 차이를 자리와 weight 계산으로 설명한다.
6. LinearLayout 안에 LinearLayout을 넣어 로그인 화면, 계산기 숫자판, 프로필 카드를 만든다.

## 수업 흐름 (3시간)

| 부 | 시간 | 블록·예제 | 바꿔 보기 |
|---|---|---|---|
| 1부 | 0–20분 | 새 프로젝트, 두 파일, XML 읽는 법, 스크롤 틀, 블록 제목 | |
| | 20–30분 | 1. 가로로 쌓기와 크기 | 회색 줄의 `orientation`을 `vertical`로 |
| | 30–38분 | 2. 세로로 쌓기와 match_parent | 회색 세로 줄의 `layout_width`를 `wrap_content`로 |
| | 38–46분 | 3. padding과 margin | 초록 상자의 `layout_margin`을 `padding`으로 |
| | 46–60분 | 예제 1. 로그인 화면 | 로그인 버튼의 `layout_width`를 `wrap_content`로 |
| 2부 | 0–10분 | 4. weight로 나누기 | 파란 상자의 `layout_weight` 줄 삭제 |
| | 10–18분 | 5. 0dp와 wrap_content의 차이 | 0dp 줄 초록 상자의 글자를 `A` 20개로 |
| | 18–26분 | 6. 세로 weight와 weightSum | 회색 세로 줄에 `weightSum="6"` 추가 |
| | 26–34분 | 7. gravity | 아래 회색 줄의 `gravity`를 위 상자와 같은 값으로 |
| | 34–42분 | 8. layout_gravity | `start` 상자의 `layout_gravity`를 `bottom`으로 |
| | 42–60분 | 예제 2. 계산기 숫자판 | `7` 버튼의 `layout_weight`를 `2`로 |
| 3부 | 0–10분 | 9. visibility | 블록 4 파란 상자에 `visibility="gone"` 추가 |
| | 10–20분 | 10. LinearLayout 안에 LinearLayout | 안쪽 LinearLayout의 `orientation`을 `horizontal`로 |
| | 20–45분 | 예제 3. 프로필 카드 목록 | 첫 카드 글 칸을 `wrap_content`로, weight 삭제 |
| | 45–55분 | 전체 정리, 자주 하는 실수 | |
| | 55–60분 | 확인 목록 점검, 캡처 세 장과 XML 제출 | |

부 사이의 쉬는 시간은 수업 운영에 맞춘다. 세 부 모두 같은 프로젝트의 같은 `activity_main.xml`에 이어서 붙이므로, 1부를 마친 프로젝트를 2부·3부에도 그대로 연다.

## 자료

| 자료 | 내용 |
|---|---|
| [슬라이드](slides.md) · [English](slides_en.md) | 블록마다 개념, 소스, 결과 슬라이드. 예제는 설계부터 완성까지 |
| [따라하기](walkthrough.md) | 21단계. 블록과 예제마다 넣을 코드, 줄별 설명, 바꿔 보기 |
| [실습지](lab.md) | 시간표, 블록별로 보여야 할 화면, 바꿔 보기 표, 확인 목록, 제출, 더 해 보기, 막혔을 때 |
| [예제](examples/README.md) | 완성 `activity_main.xml`과 템플릿 `MainActivity.kt` |

## 준비

- Android Studio와 에뮬레이터. 실습실 PC에 설치된 것을 사용하며 버전은 수업 공지를 따른다.
- [2주차](../../weeks/week02_views_layout/README.md)에서 LinearLayout의 `orientation`·`gravity`·`wrap_content`를 한 번 써 본 상태를 전제로 한다. 처음 보는 학생도 따라하기 순서대로 하면 끝낼 수 있다.
- 정규 주차의 선수 조건이나 평가 항목이 아니다.
