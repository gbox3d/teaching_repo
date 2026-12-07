# UI 특강 예제 — LinearLayout 블록 10개와 응용 예제 3개

**Empty Views Activity**로 만든 `LinearLayoutLab` 프로젝트를 기준으로 한다.
아래 파일은 3시간 특강의 **완성본**이다. 먼저 [따라하기](../walkthrough.md)를 순서대로 하고, 막히면 내 코드와 비교한다.

## 파일과 넣을 위치

| 예제 파일 | 내 프로젝트에서 바꿀 파일 |
|---|---|
| [activity_main.xml](activity_main.xml) | `app › res › layout › activity_main.xml` |
| [MainActivity.kt](MainActivity.kt) | `app › kotlin+java › com.example.linearlayoutlab › MainActivity.kt` — 템플릿이 만든 그대로이며 고치지 않는다 |

`MainActivity.kt`를 복사할 때 첫 줄 `package ...`는 내 프로젝트의 첫 줄을 그대로 둔다.

## 화면 구조

```text
ScrollView (@+id/main)
└── LinearLayout (vertical, padding 16dp)
    ├── 블록 1   회색 가로 줄: A, BBBB(wrap_content), 100dp
    ├── 블록 2   회색 세로 줄: wrap_content, match_parent, 200dp × 60dp
    ├── 블록 3   회색 세로 줄: padding 24dp 상자, layout_margin 24dp 상자
    ├── 예제 1   로그인 화면: 제목, EditText 2개, 버튼, 링크 줄(가로)
    ├── 블록 4   회색 가로 줄: 폭 0dp, weight 1 1 2
    ├── 블록 5   회색 가로 줄 2개: wrap_content + weight, 0dp + weight
    ├── 블록 6   회색 세로 줄(높이 200dp): 높이 0dp, weight 1 2
    ├── 블록 7   gravity 상자(높이 100dp) + gravity="center" 가로 줄
    ├── 블록 8   layout_gravity 상자 3개 + 가로 줄 안의 상자 3개
    ├── 예제 2   계산기 숫자판: 표시창(높이 120dp) + 버튼 줄 4개(높이 72dp)
    ├── 블록 9   회색 가로 줄 2개: B가 invisible, B가 gone
    ├── 블록 10  회색 가로 줄 안에 64dp 상자와 세로 LinearLayout
    └── 예제 3   프로필 카드 3장: 사진, 글 칸(0dp, weight 1), 배지
```

`ScrollView`는 자식을 하나만 가질 수 있으므로 블록과 예제는 모두 안쪽 LinearLayout에 넣는다. 파일 안의 `<!-- 블록 N: ... -->`, `<!-- 예제 N: ... -->` 주석이 각 부분의 시작이다.

- 상자 색은 세 가지다. 분홍 `#FFCDD2`, 초록 `#C8E6C9`, 파랑 `#BBDEFB`. 회색 `#EEEEEE`는 부모 LinearLayout의 범위를 보여 준다.
- 숫자판 버튼 16개는 모두 `layout_width="0dp"`, `layout_weight="1"`, `layout_margin="4dp"`로 같고 `android:text`만 다르다.
- 프로필 카드 세 장은 구조가 같고 글자만 다르다. 둘째 카드는 배지가 `android:visibility="gone"`이다.
- 버튼과 입력칸에는 id도 클릭 코드도 없다. 이 특강은 화면 배치만 다룬다.
