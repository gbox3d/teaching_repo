---
marp: true
theme: default
paginate: true
header: 모바일프로그래밍 · UI 특강
footer: LinearLayout 3시간 · 블록 10개와 예제 3개
---

# UI 특강: LinearLayout 블록 10개와 응용 예제 3개

스크롤 화면 하나에 속성별 **블록**을 차례로 쌓습니다. 부가 끝날 때마다 그 부에서 배운 속성으로 **응용 예제**를 하나씩 만듭니다.
XML만 씁니다. Kotlin 코드는 고치지 않습니다.

| 부 | 블록 | 응용 예제 |
|---|---|---|
| 1 | 1 가로로 쌓기와 크기 · 2 세로로 쌓기와 match_parent · 3 padding과 margin | 예제 1 로그인 화면 |
| 2 | 4 weight로 나누기 · 5 0dp와 wrap_content의 차이 · 6 세로 weight와 weightSum · 7 gravity · 8 layout_gravity | 예제 2 계산기 숫자판 |
| 3 | 9 visibility · 10 LinearLayout 안에 LinearLayout | 예제 3 프로필 카드 목록 |

---

# 오늘 3시간

| 부 | 시간 | 내용 |
|---|---|---|
| 1부 | 60분 | 새 프로젝트, XML 읽는 법, 스크롤 틀, 블록 1~3, 예제 1 로그인 화면 |
| 2부 | 60분 | 블록 4~8, 예제 2 계산기 숫자판 |
| 3부 | 60분 | 블록 9~10, 예제 3 프로필 카드 목록, 전체 정리, 제출 |

- 프로젝트는 하나만 만듭니다. 세 부 모두 같은 `activity_main.xml`에 이어서 붙입니다.
- 부 사이의 쉬는 시간은 수업 운영에 맞춥니다.

---

# 블록 하나를 익히는 순서

1. **개념**: 슬라이드의 그림과 숫자로 속성이 하는 일을 봅니다.
2. **소스**: 블록 코드를 한 줄씩 읽습니다.
3. **입력·실행**: 블록을 붙여 넣고 실행해서 결과를 확인합니다.
4. **바꿔 보기**: 속성 하나를 바꾸기 **전에** 결과를 예상해 실습지 표에 적고, 실행해서 실제 결과를 적습니다.
5. 원래대로 되돌리고 다음 블록으로 갑니다.

결과 슬라이드의 숫자(dp)는 이 수업 에뮬레이터(화면 폭 411dp) 기준입니다. 폰이 다르면 숫자는 달라도 비율과 배치는 같습니다.

---

# 1부 — 쌓기, 크기, 여백 그리고 로그인 화면

| 시간 | 내용 |
|---|---|
| 0–10분 | 새 프로젝트, 화면을 만드는 두 파일 |
| 10–20분 | XML 읽는 법, Code·Split·Design 보기, 스크롤 틀, 블록 제목 |
| 20–30분 | 블록 1: 가로로 쌓기와 크기 |
| 30–38분 | 블록 2: 세로로 쌓기와 match_parent |
| 38–46분 | 블록 3: padding과 margin |
| 46–60분 | 예제 1: 로그인 화면 |

---

## 1부 · 0–10분 — 새 프로젝트 만들기

1. **File › New › New Project**
2. **Phone and Tablet** → **Empty Views Activity** → **Next**
3. Name `LinearLayoutLab`, Language **Kotlin**, 나머지 칸은 1주차와 같게 → **Finish**
4. 아래쪽 진행 표시(Gradle 동기화)가 끝나면 **Run ▶** → `Hello World!` 확인

**Empty Activity**가 아닙니다. **Empty Views Activity**여야 `activity_main.xml`이 생깁니다.
Package name은 `com.example.linearlayoutlab`으로 자동으로 채워집니다.

---

## 1부 · 0–10분 — 화면을 만드는 두 파일

| 파일 | 하는 일 | 오늘 |
|---|---|---|
| `app › res › layout › activity_main.xml` | 화면에 **무엇을 어떻게** 놓을지 적습니다 | 이 파일만 고칩니다 |
| `app › kotlin+java › ... › MainActivity.kt` | 앱이 시작될 때 할 일을 적습니다 | 그대로 둡니다 |

```kotlin
setContentView(R.layout.activity_main)
```

- `MainActivity.kt`의 이 줄이 `activity_main.xml`을 화면으로 만듭니다.
- XML 파일 이름 `activity_main`이 코드에서는 `R.layout.activity_main`이 됩니다.

---

## 1부 · 10–20분 ① — XML 읽는 법: 태그와 속성

```xml
<LinearLayout
    android:layout_width="match_parent"
    android:orientation="vertical">

    <TextView
        android:text="A" />

</LinearLayout>
```

- `<LinearLayout ...>`처럼 꺾쇠로 연 것을 **태그**, 그 안의 `이름="값"`을 **속성**이라고 합니다.
- 자식이 있는 태그는 `>`로 열고 `</LinearLayout>`으로 닫습니다. 자식이 없는 태그는 `/>`로 한 번에 닫습니다.
- 태그 안에 들어 있는 태그가 **자식**, 감싼 태그가 **부모**입니다. 위 코드에서 TextView는 LinearLayout의 자식입니다.
- 속성 이름 앞의 `android:`는 Android가 정한 속성이라는 표시입니다.

---

## 1부 · 10–20분 ② — Code·Split·Design 보기

`activity_main.xml`을 열면 오른쪽 위에 보기 버튼 세 개가 있습니다.

| 보기 | 보이는 것 | 쓰는 때 |
|---|---|---|
| **Code** | XML 글자만 | 코드를 입력할 때 |
| **Split** | XML과 미리보기를 나란히 | 입력하면서 결과를 볼 때 |
| **Design** | 미리보기와 Component Tree | 화면 구조를 확인할 때 |

- 미리보기에서 View를 누르면 XML의 해당 줄로 갑니다. 반대로 XML 줄을 누르면 미리보기에서 그 View에 테두리가 생깁니다.
- **Component Tree**는 부모·자식 관계를 나무 모양으로 보여 줍니다.
- 미리보기와 에뮬레이터가 조금 다를 수 있습니다. 최종 확인은 **Run ▶**으로 합니다.

---

## 1부 · 10–20분 ③ — 스크롤 틀

`activity_main.xml` → **Code** → 내용을 모두 지우고 입력합니다.

```xml
<?xml version="1.0" encoding="utf-8"?>
<ScrollView xmlns:android="http://schemas.android.com/apk/res/android"
    android:id="@+id/main"
    android:layout_width="match_parent"
    android:layout_height="match_parent">

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:orientation="vertical"
        android:padding="16dp">

        <!-- 블록을 여기에 차례로 넣는다 -->

    </LinearLayout>

</ScrollView>
```

---

## 1부 · 10–20분 ③ — 스크롤 틀의 규칙

- `ScrollView`는 내용이 화면보다 길면 위아래로 스크롤하게 해 줍니다.
- `ScrollView`는 자식을 **하나만** 가집니다. 블록은 모두 안쪽 세로 LinearLayout에 넣습니다. 둘째 자식을 넣으면 앱이 실행하자마자 꺼집니다.
- 안쪽 LinearLayout의 높이는 `wrap_content`입니다. 블록을 넣을수록 길어지고, 화면보다 길어지면 스크롤됩니다.
- `android:id="@+id/main"`은 지우지 않습니다. `MainActivity.kt`가 이 이름으로 바깥 틀을 찾습니다.
- 바깥 틀(`ScrollView`)의 padding은 `MainActivity.kt`의 템플릿 코드가 상태 표시줄·내비게이션 바 크기로 다시 정합니다. 그래서 화면 가장자리 여백 16dp는 안쪽 LinearLayout에 줍니다.

---

## 1부 · 10–20분 ④ — 블록 제목은 모두 같은 모양

```xml
<!-- 블록 1: 가로로 쌓기와 크기 -->
<TextView
    android:layout_width="wrap_content"
    android:layout_height="wrap_content"
    android:layout_marginTop="24dp"
    android:text="1. 가로로 쌓기와 크기"
    android:textSize="20sp"
    android:textStyle="bold" />
```

- 블록마다 주석 한 줄과 제목 TextView를 먼저 넣습니다. 복사해서 글자만 바꿉니다.
- 블록 코드는 `<!-- 블록을 여기에 차례로 넣는다 -->` 자리, 곧 안쪽 `</LinearLayout>` 바로 위에 이어 붙입니다.
- `<!-- ... -->`는 **주석**입니다. 화면에 나오지 않고, 파일에서 블록을 찾는 표시가 됩니다.

---

## 1부 · 20–30분 블록 1 — 개념: 쌓는 방향과 크기

```text
orientation="horizontal"           orientation="vertical"

[ A ][ B ][ C ]                    [ A ]
                                   [ B ]
                                   [ C ]
```

| 크기 값 | 뜻 |
|---|---|
| `wrap_content` | 내용(글자)에 맞춘 크기 |
| `100dp` 같은 고정값 | 적은 크기 그대로. 내용과 상관없음 |
| `match_parent` | 부모 크기만큼 |

- LinearLayout은 자식을 **넣은 순서대로** 한 방향으로 놓습니다. 자리가 모자라도 다음 줄로 넘어가지 않습니다.
- `layout_width`와 `layout_height`는 모든 View에 **반드시** 적습니다.

---

## 1부 · 20–30분 블록 1 — 개념: dp와 sp

- 화면의 점 하나가 **px**입니다. 폰마다 같은 넓이에 들어 있는 px 수(밀도, dpi)가 다릅니다.
- **dp**는 밀도와 상관없이 비슷한 실제 크기로 보이게 만든 단위입니다. `px = dp × (dpi ÷ 160)`입니다.
- 이 수업 에뮬레이터는 420dpi입니다. 1dp가 2.625px이고, 폭 1080px 화면은 약 411dp입니다.
- **sp**는 글자 크기 단위입니다. dp와 같지만 사용자가 설정에서 글자 크기를 키우면 함께 커집니다.

| 무엇 | 단위 | 예 |
|---|---|---|
| 폭·높이·여백 | `dp` | `100dp`, `16dp` |
| 글자 크기 | `sp` | `20sp`, `24sp` |

---

## 1부 · 20–30분 블록 1 — 소스

```xml
<LinearLayout
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    android:layout_marginTop="8dp"
    android:background="#EEEEEE"
    android:orientation="horizontal">

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:background="#FFCDD2"
        android:text="A"
        android:textSize="24sp" />

    <!-- BBBB 상자: A와 같고 색 #C8E6C9, 글자 BBBB -->

    <TextView
        android:layout_width="100dp"
        android:layout_height="wrap_content"
        android:background="#BBDEFB"
        android:text="100dp"
        android:textSize="24sp" />

</LinearLayout>
```

---

## 1부 · 20–30분 블록 1 — 결과

```text
[A][BBBB][100dp   ]...........................
 16  59    100              204dp 남음 (회색)
```

| View | `layout_width` | 실제 폭 |
|---|---|---|
| 분홍 `A` | `wrap_content` | 약 16dp (글자 A만큼) |
| 초록 `BBBB` | `wrap_content` | 약 59dp (글자 BBBB만큼) |
| 파란 `100dp` | `100dp` | 100dp |
| 회색 줄 | `match_parent` | 379dp (화면 411dp − 양쪽 padding 16dp) |

- 배경색은 View가 차지한 넓이를 보여 줍니다. 크기를 공부할 때 배경색을 칠하면 바로 보입니다.
- **바꿔 보기**: 회색 줄의 `orientation`을 `vertical`로

---

## 1부 · 30–38분 블록 2 — 개념: 세로로 쌓기

```text
회색 세로 줄 (orientation="vertical")
+-------------------------------------+
|[wrap_content]                       |   폭: 글자만큼
|[match_parent                       ]|   폭: 부모만큼
|[200dp x 60dp     ]                  |   폭 200dp, 높이 60dp
|                  |                  |
+-------------------------------------+
```

- 세로 줄에서는 자식이 위에서 아래로 쌓이고, **폭**은 자식마다 따로 정합니다.
- `match_parent`는 "부모만큼"입니다. 부모의 크기가 먼저 정해져 있어야 그만큼을 쓸 수 있습니다.
- 높이도 같은 규칙입니다. `60dp`로 고정하면 글자 높이와 상관없이 60dp입니다.

---

## 1부 · 30–38분 블록 2 — 소스

```xml
<LinearLayout
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    android:layout_marginTop="8dp"
    android:background="#EEEEEE"
    android:orientation="vertical">

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:background="#FFCDD2"
        android:text="wrap_content"
        android:textSize="20sp" />

    <!-- 초록: layout_width="match_parent", 글자 match_parent -->
    <!-- 파랑: layout_width="200dp", layout_height="60dp" -->

</LinearLayout>
```

초록과 파랑 상자는 분홍 상자를 복사해 크기·색·글자만 바꿉니다. 전체 코드는 따라하기에 있습니다.

---

## 1부 · 30–38분 블록 2 — 결과

| View | 폭 | 높이 |
|---|---|---|
| 분홍 `wrap_content` | 약 121dp (글자만큼) | 글자만큼 |
| 초록 `match_parent` | 379dp (회색 줄 전체) | 글자만큼 |
| 파랑 `200dp × 60dp` | 200dp | 60dp |

- 회색 세로 줄의 높이는 `wrap_content`라서 세 상자의 높이를 더한 만큼입니다.
- 회색 줄의 폭은 `match_parent`라서 화면 폭에서 padding을 뺀 379dp입니다.
- **바꿔 보기**: 회색 세로 줄의 `layout_width`를 `wrap_content`로. 부모가 "내용에 맞춤"이 되면, "부모만큼"인 초록 상자는 어떻게 될지 예상합니다.

---

## 1부 · 38–46분 블록 3 — 개념: padding과 margin

```text
          margin: 테두리 바깥 여백, 칠해지지 않음
      +--------------------------------+   <- View의 테두리
      |   padding                      |   <- 테두리 안쪽 여백, 칠해짐
      |      +--------------------+    |
      |      |  ABC               |    |   <- 글자(내용)
      |      +--------------------+    |
      +--------------------------------+
```

| 속성 | 위치 | 배경색 | 크기 |
|---|---|---|---|
| `android:padding` | 테두리 **안쪽** | 칠해집니다 | View가 커집니다 |
| `android:layout_margin` | 테두리 **바깥쪽** | 칠해지지 않습니다 | View는 그대로, 둘레에 틈 |

---

## 1부 · 38–46분 블록 3 — 개념: 한쪽에만 주기

| 한쪽만 | padding | margin |
|---|---|---|
| 위 | `paddingTop` | `layout_marginTop` |
| 아래 | `paddingBottom` | `layout_marginBottom` |
| 시작(왼쪽) | `paddingStart` | `layout_marginStart` |
| 끝(오른쪽) | `paddingEnd` | `layout_marginEnd` |
| 좌우 둘 다 | `paddingHorizontal` | `layout_marginHorizontal` |
| 위아래 둘 다 | `paddingVertical` | `layout_marginVertical` |

- 왼쪽·오른쪽 대신 `Start`·`End`를 씁니다. 오른쪽에서 왼쪽으로 읽는 언어에서는 자동으로 뒤집힙니다.
- margin은 `layout_`으로 시작합니다. 부모에게 "내 둘레를 비워 달라"고 요청하는 속성이기 때문입니다.
- 블록 제목의 `layout_marginTop="24dp"`가 블록 사이를 띄우는 margin입니다.

---

## 1부 · 38–46분 블록 3 — 소스

```xml
<LinearLayout
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    android:layout_marginTop="8dp"
    android:background="#EEEEEE"
    android:orientation="vertical">

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:background="#FFCDD2"
        android:padding="24dp"
        android:text="padding 24dp"
        android:textSize="20sp" />

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_margin="24dp"
        android:background="#C8E6C9"
        android:text="margin 24dp"
        android:textSize="20sp" />

</LinearLayout>
```

---

## 1부 · 38–46분 블록 3 — 결과

```text
+-------------------------------------+
|[                    ]               |
|[    padding 24dp    ]               |   <- 분홍: 글자 둘레 24dp까지 분홍
|[                    ]               |
|                                     |
|    [margin 24dp]                    |   <- 초록: 글자에 딱 맞고, 둘레 24dp는 회색
|                                     |
+-------------------------------------+
```

- 분홍 상자는 padding만큼 커졌고, 그 자리가 분홍으로 칠해졌습니다.
- 초록 상자는 크기가 그대로이고, 위·아래·왼쪽에 회색 틈이 생겼습니다. 오른쪽 24dp도 비어 있지만 남는 자리와 섞여 보이지 않습니다.
- **바꿔 보기**: 초록 상자의 `android:layout_margin="24dp"`를 `android:padding="24dp"`로

---

## 1부 · 46–60분 예제 1 — 로그인 화면 설계

```text
+------------------------------------
| 로그인
| [아이디                        ]
| [비밀번호                      ]
| [            로그인            ]
| 아이디 찾기   회원가입
+------------------------------------
```

| 부분 | View와 속성 | 쓰는 블록 |
|---|---|---|
| 회색 틀 | 세로 LinearLayout, padding 16dp | 블록 2, 블록 3 |
| 제목 `로그인` | TextView, 28sp, 굵게 | |
| 입력칸 두 개와 버튼 | EditText 두 개와 Button, 폭 `match_parent`, 칸 사이 `layout_marginTop`, 버튼 높이 56dp | 블록 2, 블록 3 |
| 링크 줄 | 가로 LinearLayout 안에 TextView 두 개, 글자만큼(`wrap_content`) | 블록 1 |

---

## 1부 · 46–60분 예제 1 — 새 View: EditText

```xml
<EditText
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    android:layout_marginTop="16dp"
    android:hint="아이디"
    android:inputType="text" />
```

- **EditText**는 글자를 입력받는 칸입니다. 누르면 키보드가 올라옵니다.
- `android:hint`는 칸이 비어 있을 때 흐리게 보이는 안내 글자입니다. 입력을 시작하면 사라집니다.
- `android:inputType`은 키보드 종류와 표시 방식을 정합니다. `text`는 일반 글자, `textPassword`는 입력한 글자를 점으로 가립니다.
- 노란 경고(autofillHints)가 보일 수 있습니다. 실행에는 문제가 없습니다.

---

## 1부 · 46–60분 예제 1 — 소스 ① 상자와 입력칸

```xml
<LinearLayout
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    android:layout_marginTop="8dp"
    android:background="#EEEEEE"
    android:orientation="vertical"
    android:padding="16dp">

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="로그인"
        android:textSize="28sp"
        android:textStyle="bold" />

    <!-- 아이디 EditText: 앞 장의 코드 -->
    <!-- 비밀번호 EditText: marginTop 8dp, hint 비밀번호, inputType textPassword -->
```

---

## 1부 · 46–60분 예제 1 — 소스 ② 버튼과 링크 줄

```xml
    <Button
        android:layout_width="match_parent"
        android:layout_height="56dp"
        android:layout_marginTop="16dp"
        android:text="로그인" />

    <LinearLayout
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_marginTop="8dp"
        android:orientation="horizontal">

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:padding="8dp"
            android:text="아이디 찾기" />

        <!-- 회원가입 TextView: 같은 모양 -->

    </LinearLayout>

</LinearLayout>
```

---

## 1부 · 46–60분 예제 1 — 결과

- 입력칸 두 개와 로그인 버튼이 상자 폭(화면 폭 − 바깥 padding − 상자 padding)을 꽉 채웁니다.
- 아이디 칸을 눌러 글자를 입력해 봅니다. 비밀번호 칸은 입력한 글자가 점으로 보입니다.
- 링크 줄의 두 TextView는 padding 8dp 덕분에 글자보다 넓은 자리를 차지합니다. 손가락으로 누르기 쉬워집니다.
- 버튼은 눌러도 아무 일도 하지 않습니다. 동작은 Kotlin 코드가 맡는 일이고, 이번 특강의 범위가 아닙니다.
- **바꿔 보기**: 로그인 버튼의 `layout_width`를 `wrap_content`로

---

# 2부 — weight, gravity, layout_gravity 그리고 계산기 숫자판

| 1부 복습 | 한 줄 정리 |
|---|---|
| `orientation` | 자식을 가로나 세로로, 넣은 순서대로 쌓는다 |
| `wrap_content` · `dp` · `match_parent` | 내용만큼 · 적은 만큼 · 부모만큼 |
| `padding` · `layout_margin` | 테두리 안쪽(칠해짐) · 바깥쪽(칠해지지 않음) |

| 시간 | 내용 |
|---|---|
| 0–10분 | 블록 4: weight로 나누기 |
| 10–18분 | 블록 5: 0dp와 wrap_content의 차이 |
| 18–26분 | 블록 6: 세로 weight와 weightSum |
| 26–34분 | 블록 7: gravity |
| 34–42분 | 블록 8: layout_gravity |
| 42–60분 | 예제 2: 계산기 숫자판 |

---

## 2부 · 0–10분 블록 4 — 개념: weight는 남는 공간을 나눕니다

LinearLayout은 자식 크기를 두 번에 나눠 정합니다.

1. weight가 없는 자식, 그리고 weight가 있어도 `0dp`가 아닌 크기를 먼저 잽니다.
2. 부모 크기에서 1번을 모두 뺀 **남는 공간**을 weight 비율대로 나눠 줍니다.

```text
남는 폭 = 부모 폭 − (먼저 잰 크기의 합)
내 몫 = 남는 폭 × (내 weight ÷ weight 합)

부모 379dp, 세 상자 모두 0dp, weight 1 · 1 · 2
남는 폭 = 379 − 0 = 379dp
몫 = 379 × 1/4, 379 × 1/4, 379 × 2/4 = 약 95dp, 95dp, 190dp
```

- 가로 줄에서는 **폭**을 나눕니다. 그래서 `layout_width`를 `0dp`로 비워 둡니다.

---

## 2부 · 0–10분 블록 4 — 소스

```xml
<!-- 바깥: 블록 1과 같은 회색 가로 LinearLayout -->

<TextView
    android:layout_width="0dp"
    android:layout_height="wrap_content"
    android:layout_weight="1"
    android:background="#FFCDD2"
    android:text="1"
    android:textSize="24sp" />

<!-- 초록: 같은 모양, 색 #C8E6C9, weight 1 -->

<TextView
    android:layout_width="0dp"
    android:layout_height="wrap_content"
    android:layout_weight="2"
    android:background="#BBDEFB"
    android:text="2"
    android:textSize="24sp" />
```

---

## 2부 · 0–10분 블록 4 — 결과

```text
[    1     ][    1     ][          2          ]
   95dp        95dp              190dp
```

- 세 상자가 회색 줄을 빈틈없이 채웁니다. 파란 상자가 줄의 절반입니다.
- weight 숫자는 비율입니다. `1, 1, 2`와 `2, 2, 4`와 `0.5, 0.5, 1`은 모두 같은 결과입니다.
- 화면 폭이 다른 폰에서도 1:1:2는 그대로 유지됩니다. 고정 dp로는 할 수 없는 일입니다.
- **바꿔 보기**: 파란 상자의 `android:layout_weight="2"` 줄 삭제. 폭이 `0dp`인 채로 weight가 없어지면 어떻게 될지 예상합니다.

---

## 2부 · 10–18분 블록 5 — 개념: 0dp와 wrap_content의 차이

weight는 **남는** 공간만 나눕니다. 처음 크기가 `wrap_content`이면 글자 폭을 먼저 갖고, 남는 공간을 그 위에 더 받습니다.

```text
부모 379dp, 상자 두 개 모두 weight 1
글자 폭: A = 16dp, AAAAAAAAAA = 157dp

wrap_content:  남는 폭 = 379 − (16 + 157) = 206dp, 각자 103dp씩 더 받음
               A: 16 + 103 = 119dp     AAAAAAAAAA: 157 + 103 = 260dp

0dp:           남는 폭 = 379 − 0 = 379dp, 각자 절반
               A: 190dp                AAAAAAAAAA: 190dp
```

- **똑같이** 나누려면 `0dp`를 씁니다. 글자 길이와 상관없이 weight 비율이 그대로 폭이 됩니다.

---

## 2부 · 10–18분 블록 5 — 소스

```xml
<!-- 첫째 줄: 회색 가로 LinearLayout 안에 -->
<TextView
    android:layout_width="wrap_content"
    android:layout_height="wrap_content"
    android:layout_weight="1"
    android:background="#FFCDD2"
    android:text="A"
    android:textSize="24sp" />

<TextView
    android:layout_width="wrap_content"
    android:layout_height="wrap_content"
    android:layout_weight="1"
    android:background="#C8E6C9"
    android:text="AAAAAAAAAA"
    android:textSize="24sp" />

<!-- 둘째 줄: 첫째 줄을 복사하고 두 상자의 layout_width만 0dp로 -->
```

---

## 2부 · 10–18분 블록 5 — 결과

```text
wrap_content  [A         ][AAAAAAAAAA                ]    119dp : 260dp
0dp           [A                ][AAAAAAAAAA         ]    190dp : 190dp
```

- 두 줄은 weight가 같은데 나뉜 폭이 다릅니다. 차이는 처음 크기(`wrap_content`와 `0dp`)뿐입니다.
- 계산기 버튼, 탭 메뉴처럼 칸을 똑같이 나눌 때는 `0dp`를 씁니다.
- Android Studio는 weight가 있는데 `0dp`가 아닌 곳에 노란 경고(InefficientWeight)를 띄웁니다. 크기를 두 번 재야 해서 느리다는 뜻입니다.
- **바꿔 보기**: 둘째 줄(0dp) 초록 상자의 글자를 `A` 20개로. 폭이 고정된 칸에 글자가 넘치면 어떻게 될지 예상합니다.

---

## 2부 · 18–26분 블록 6 — 개념: 세로 weight와 weightSum

- 세로 LinearLayout에서 weight는 **높이**를 나눕니다. 자식 높이를 `0dp`로 둡니다.
- 나눌 높이가 있어야 합니다. 이 블록은 회색 줄 높이를 `200dp`로 정했습니다.
- 스크롤 안의 안쪽 LinearLayout은 높이가 `wrap_content`라 남는 높이가 없습니다. 그래서 블록을 그 안에 바로 weight로 나누지 않습니다.

```text
weightSum이 없으면: weight 합 = 1 + 2 = 3
    -> 1/3, 2/3 (빈칸 없음)
weightSum="6"이면: 전체를 6으로 봄
    -> 1/6, 2/6, 나머지 3/6은 빈칸
```

- `android:weightSum`은 부모에 적습니다. 전체를 몇으로 볼지 정합니다. 없으면 자식 weight의 합입니다.

---

## 2부 · 18–26분 블록 6 — 소스

```xml
<LinearLayout
    android:layout_width="match_parent"
    android:layout_height="200dp"
    android:layout_marginTop="8dp"
    android:background="#EEEEEE"
    android:orientation="vertical">

    <TextView
        android:layout_width="match_parent"
        android:layout_height="0dp"
        android:layout_weight="1"
        android:background="#FFCDD2"
        android:text="1"
        android:textSize="24sp" />

    <!-- 파랑: layout_weight="2", 색 #BBDEFB, 글자 2 -->

</LinearLayout>
```

---

## 2부 · 18–26분 블록 6 — 결과

```text
+-----------------------------+
| 1                           |   약 67dp  (200 × 1/3)
+-----------------------------+
| 2                           |
|                             |   약 133dp (200 × 2/3)
|                             |
+-----------------------------+
```

- 가로 블록 4와 같은 계산을 높이에 합니다. 높이 200dp를 1:2로 나눴습니다.
- **바꿔 보기**: 회색 세로 줄에 `android:weightSum="6"` 추가. 두 상자의 높이와 빈칸을 dp로 예상해 봅니다.

---

## 2부 · 26–34분 블록 7 — 개념: gravity는 내 안의 내용을 옮깁니다

```text
top|start                top|center_horizontal          top|end
center_vertical|start    center                         center_vertical|end
bottom|start             bottom|center_horizontal       bottom|end
```

- 가로 위치(`start`·`center_horizontal`·`end`)와 세로 위치(`top`·`center_vertical`·`bottom`)를 `|`로 이어 씁니다. `center`는 둘 다 가운데입니다.
- 한쪽만 적으면 다른 쪽은 기본값(위, 시작)입니다.
- TextView의 `gravity`는 **글자**를 옮깁니다.
- LinearLayout의 `gravity`는 **자식 View 전체**를 한 덩어리로 옮깁니다.

---

## 2부 · 26–34분 블록 7 — 소스

```xml
<TextView
    android:layout_width="match_parent"
    android:layout_height="100dp"
    android:layout_marginTop="8dp"
    android:background="#EEEEEE"
    android:gravity="end|bottom"
    android:text="gravity: end|bottom"
    android:textSize="20sp" />

<LinearLayout
    android:layout_width="match_parent"
    android:layout_height="100dp"
    android:layout_marginTop="8dp"
    android:background="#EEEEEE"
    android:gravity="center"
    android:orientation="horizontal">

    <!-- 상자 A(분홍), B(초록): 블록 1의 A 상자와 같은 모양 -->

</LinearLayout>
```

---

## 2부 · 26–34분 블록 7 — 결과

```text
+-------------------------------------+
|                                     |   TextView, gravity="end|bottom"
|                 gravity: end|bottom |   -> 글자가 상자 안 오른쪽 아래
+-------------------------------------+
+-------------------------------------+
|                [A][B]               |   LinearLayout, gravity="center"
+-------------------------------------+   -> 자식 A, B가 한 덩어리로 가운데
```

- 두 회색 상자 모두 높이가 100dp로 고정이라 위아래로 옮길 자리가 있습니다. 높이가 `wrap_content`였다면 위아래로는 움직일 자리가 없습니다.
- **바꿔 보기**: 아래 회색 줄(LinearLayout)의 `gravity`를 `end|bottom`으로

---

## 2부 · 34–42분 블록 8 — 개념: layout_gravity는 부모 안에서 나를 옮깁니다

| 속성 | 누가 적나 | 옮기는 것 |
|---|---|---|
| `android:gravity` | 부모(또는 TextView 자신) | 내 안의 글자·자식 전체 |
| `android:layout_gravity` | 자식 | 부모 안에서 **나 하나** |

- `layout_gravity`는 부모가 쌓는 방향과 **다른 방향**으로만 작동합니다.
- 세로 LinearLayout 안: 위아래 자리는 쌓는 순서로 이미 정해졌으므로, `start`·`center_horizontal`·`end`(가로 위치)만 정할 수 있습니다.
- 가로 LinearLayout 안: 좌우 자리가 순서로 정해졌으므로, `top`·`center_vertical`·`bottom`(세로 위치)만 정할 수 있습니다.
- 자식마다 다른 위치를 줄 수 있습니다. 부모의 `gravity`는 모든 자식을 한꺼번에 옮깁니다.

---

## 2부 · 34–42분 블록 8 — 소스

```xml
<!-- 안쪽 세로 LinearLayout에 바로: start, center_horizontal, end 세 개 -->
<TextView
    android:layout_width="wrap_content"
    android:layout_height="wrap_content"
    android:layout_gravity="start"
    android:layout_marginTop="8dp"
    android:background="#FFCDD2"
    android:text="start"
    android:textSize="20sp" />

<!-- 높이 100dp 회색 가로 줄 안에: top, center_vertical, bottom 세 개 -->
<TextView
    android:layout_width="wrap_content"
    android:layout_height="wrap_content"
    android:layout_gravity="top"
    android:background="#FFCDD2"
    android:text="top"
    android:textSize="20sp" />
```

---

## 2부 · 34–42분 블록 8 — 결과

```text
[start]                                       세로 부모 안: 가로 위치
           [center_horizontal]
                                     [end]
+-------------------------------------------+
|[top]                                      |  가로 부모 안: 세로 위치
|     [center_vertical]                     |
|                      [bottom]             |
+-------------------------------------------+
```

- 위 세 상자는 위에서 아래로 쌓인 순서는 그대로이고, 가로 위치만 다릅니다.
- 아래 세 상자는 왼쪽부터 놓인 순서는 그대로이고, 세로 위치만 다릅니다.
- **바꿔 보기**: `start` 상자의 `layout_gravity`를 `bottom`으로. 세로 부모 안에서 세로 위치를 요청하면 어떻게 될지 예상합니다.

---

## 2부 · 42–60분 예제 2 — 계산기 숫자판 설계

```text
표시창 TextView     높이 120dp, gravity end|bottom, padding 16dp, margin 4dp
LinearLayout(가로)  높이 72dp   [7] [8] [9] [÷]
LinearLayout(가로)  높이 72dp   [4] [5] [6] [×]
LinearLayout(가로)  높이 72dp   [1] [2] [3] [−]
LinearLayout(가로)  높이 72dp   [C] [0] [=] [+]
버튼 16개: 폭 0dp, weight 1, 높이 match_parent, margin 4dp
```

| 쓰는 블록 | 어디에 |
|---|---|
| 블록 4·5 | 버튼 폭 `0dp` + weight 1 → 한 줄 네 칸을 똑같이 |
| 블록 7 | 표시창 글자를 오른쪽 아래로 |
| 블록 3 | 표시창 padding, 버튼 사이 margin |
| 블록 1·2 | 세로 부모(안쪽 LinearLayout) 안에 가로 줄 네 개 |

---

## 2부 · 42–60분 예제 2 — 표시창

```xml
<TextView
    android:layout_width="match_parent"
    android:layout_height="120dp"
    android:layout_margin="4dp"
    android:background="#EEEEEE"
    android:gravity="end|bottom"
    android:padding="16dp"
    android:text="0"
    android:textColor="#212121"
    android:textSize="48sp" />
```

- 높이를 `120dp`로 정합니다. 스크롤 안에서는 남는 높이가 없어 세로 weight로 "남은 높이 전부"를 줄 수 없습니다(블록 6).
- 표시창의 margin 4dp는 버튼의 margin 4dp와 맞춰 왼쪽·오른쪽 끝선을 가지런히 합니다.
- `textColor`는 글자 색입니다. `#212121`은 거의 검정입니다.

---

## 2부 · 42–60분 예제 2 — 버튼 줄

```xml
<LinearLayout
    android:layout_width="match_parent"
    android:layout_height="72dp"
    android:orientation="horizontal">

    <Button
        android:layout_width="0dp"
        android:layout_height="match_parent"
        android:layout_margin="4dp"
        android:layout_weight="1"
        android:text="7" />

    <!-- 8, 9, ÷ 버튼도 같은 모양으로 -->

</LinearLayout>
```

- 버튼 높이 `match_parent`는 줄의 높이 72dp를 그대로 쓴다는 뜻입니다.
- 버튼 줄은 weight로 높이를 나누지 않고 72dp로 고정합니다. weight 안에 weight를 겹치면 Android Studio가 성능 경고(Nested weights)를 냅니다.

---

## 2부 · 42–60분 예제 2 — 네 줄 완성

| 줄 | 버튼 |
|---|---|
| 1줄 | `7` `8` `9` `÷` |
| 2줄 | `4` `5` `6` `×` |
| 3줄 | `1` `2` `3` `−` |
| 4줄 | `C` `0` `=` `+` |

1. `7` 버튼을 복사해 세 번 붙이고 글자를 바꿔 첫 줄을 완성합니다. 실행해서 확인합니다.
2. 첫 줄 `<LinearLayout`부터 `</LinearLayout>`까지 복사해 아래에 세 번 붙이고 글자를 바꿉니다.

- 기호 `÷ × −`는 따라하기에서 복사합니다. `/`, `*`, `-`로 써도 됩니다.
- **바꿔 보기**: `7` 버튼의 `layout_weight`를 `2`로

---

# 3부 — visibility, 중첩 그리고 프로필 카드

| 2부 복습 | 한 줄 정리 |
|---|---|
| `layout_weight` | 남는 공간을 비율대로. 똑같이 나눌 때는 크기 `0dp` |
| `weightSum` | 부모에 적는 전체 몫. 없으면 weight의 합 |
| `gravity` | 내 안의 글자·자식 전체를 옮김 |
| `layout_gravity` | 부모 안에서 나 하나를 옮김. 쌓는 방향과 다른 방향만 |

| 시간 | 내용 |
|---|---|
| 0–10분 | 블록 9: visibility |
| 10–20분 | 블록 10: LinearLayout 안에 LinearLayout |
| 20–45분 | 예제 3: 프로필 카드 목록 |
| 45–55분 | 전체 정리, 자주 하는 실수 |
| 55–60분 | 확인과 제출 |

---

## 3부 · 0–10분 블록 9 — 개념: 보이기와 숨기기

| `android:visibility` | 화면에 보임 | 자리를 차지함 |
|---|---|---|
| `visible` (기본값) | 예 | 예 |
| `invisible` | 아니요 | **예** (빈자리로 남음) |
| `gone` | 아니요 | **아니요** (없는 것처럼 다음 View가 당겨짐) |

- 앱에서는 보통 Kotlin 코드로 상황에 따라 바꿉니다. 예: 새 글이 있을 때만 `NEW` 표시, 오류가 있을 때만 안내 글자.
- 오늘은 XML에 직접 적어 배치가 어떻게 바뀌는지만 봅니다.

---

## 3부 · 0–10분 블록 9 — 소스

```xml
<!-- 첫째 줄: 회색 가로 LinearLayout 안에 A, B, C (블록 1의 A 상자 모양) -->
<TextView
    android:layout_width="wrap_content"
    android:layout_height="wrap_content"
    android:background="#C8E6C9"
    android:visibility="invisible"
    android:text="B"
    android:textSize="24sp" />

<!-- 둘째 줄: 첫째 줄을 복사하고 B의 visibility만 gone으로 -->
<TextView
    android:layout_width="wrap_content"
    android:layout_height="wrap_content"
    android:background="#C8E6C9"
    android:visibility="gone"
    android:text="B"
    android:textSize="24sp" />
```

---

## 3부 · 0–10분 블록 9 — 결과

```text
invisible   [A]   [C]........................    B 자리가 빈칸으로 남음
gone        [A][C]...........................    B가 없는 것처럼 C가 붙음
```

- 두 줄 모두 B는 보이지 않습니다. 차이는 B가 차지하던 **자리**입니다.
- `gone`인 View는 weight를 나눌 때도 빠집니다.
- **바꿔 보기**: 블록 4로 돌아가 파란 상자(weight 2)에 `android:visibility="gone"` 추가. 남은 두 상자가 폭을 어떻게 나눌지 예상합니다. 확인 후 되돌립니다.

---

## 3부 · 10–20분 블록 10 — 개념: LinearLayout 안에 LinearLayout

```text
회색 가로 LinearLayout
├── TextView       A (64dp × 64dp)
└── LinearLayout   세로
    ├── TextView   위 줄
    └── TextView   아래 줄

화면:
[ A ] 위 줄
[   ] 아래 줄
```

- LinearLayout은 한 방향만 쌓습니다. 가로와 세로를 섞으려면 LinearLayout을 **겹쳐** 넣습니다.
- 가로 줄 안에 세로 줄: 왼쪽 그림 + 오른쪽 글 두 줄. 목록 화면 한 칸의 기본 모양입니다.
- Design 보기의 **Component Tree**에서 이 나무 모양을 그대로 볼 수 있습니다.

---

## 3부 · 10–20분 블록 10 — 소스

```xml
<LinearLayout
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    android:layout_marginTop="8dp"
    android:background="#EEEEEE"
    android:orientation="horizontal">

    <!-- 상자 A: layout_width="64dp", layout_height="64dp", 분홍 -->

    <LinearLayout
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:orientation="vertical">

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="위 줄"
            android:textSize="20sp" />

        <!-- 아래 줄 TextView: 같은 모양 -->

    </LinearLayout>

</LinearLayout>
```

---

## 3부 · 10–20분 블록 10 — 결과와 겹치기 규칙

- 분홍 A 오른쪽에 글 두 줄이 위아래로 놓입니다. 바깥은 가로, 안쪽은 세로입니다.
- 닫는 태그 `</LinearLayout>`이 두 개입니다. 안쪽 것을 먼저 닫습니다. 들여쓰기를 맞추면 짝을 찾기 쉽습니다.
- 겹치는 단계는 꼭 필요한 만큼만 둡니다. 단계가 깊을수록 화면을 그리는 데 시간이 더 걸립니다.
- weight 안에 weight를 겹치면 Android Studio가 성능 경고(Nested weights)를 냅니다.
- **바꿔 보기**: 안쪽 세로 LinearLayout의 `orientation`을 `horizontal`로

---

## 3부 · 20–45분 예제 3 — 프로필 카드 설계

```text
카드: 가로 LinearLayout, padding 12dp, marginTop 8dp
+------------------------------------------------
| [홍]  홍길동                            [NEW]
|       오늘도 화이팅
+------------------------------------------------
   ^    ^                                   ^
   |    |                                   +-- 배지: wrap_content, layout_gravity center_vertical
   |    +-- 글 칸: 세로 LinearLayout, 폭 0dp + weight 1,
   |        layout_gravity center_vertical, layout_marginStart 12dp
   +-- 사진 자리: 56dp × 56dp, gravity center
```

---

## 3부 · 20–45분 예제 3 — 쓰는 블록

| 부분 | 속성 | 블록 |
|---|---|---|
| 카드 | 가로 LinearLayout, padding 12dp, marginTop 8dp | 1, 3 |
| 사진 자리 | 56dp × 56dp 고정, `gravity="center"`로 글자를 가운데 | 1, 7 |
| 글 칸 | 폭 `0dp` + weight 1 → 사진과 배지를 놓고 남는 폭 전부 | 4, 5 |
| 글 칸 | `layout_gravity="center_vertical"` → 카드 안에서 세로 가운데 | 8 |
| 글 칸 | `layout_marginStart="12dp"` → 사진과 사이 띄우기 | 3 |
| 글 칸 안 | 세로 LinearLayout에 이름과 상태 글 | 10 |
| 배지 | `layout_gravity="center_vertical"`, 둘째 카드는 `gone` | 8, 9 |

---

## 3부 · 20–45분 예제 3 — 소스 ① 카드와 사진 자리

```xml
<LinearLayout
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    android:layout_marginTop="8dp"
    android:background="#EEEEEE"
    android:orientation="horizontal"
    android:padding="12dp">

    <TextView
        android:layout_width="56dp"
        android:layout_height="56dp"
        android:background="#BBDEFB"
        android:gravity="center"
        android:text="홍"
        android:textSize="24sp" />

    <!-- 글 칸, 배지가 다음 장에 이어진다 -->
```

---

## 3부 · 20–45분 예제 3 — 소스 ② 글 칸과 배지

```xml
    <LinearLayout
        android:layout_width="0dp"
        android:layout_height="wrap_content"
        android:layout_gravity="center_vertical"
        android:layout_marginStart="12dp"
        android:layout_weight="1"
        android:orientation="vertical">

        <!-- 이름: 18sp, bold / 상태 글: 14sp -->

    </LinearLayout>

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_gravity="center_vertical"
        android:background="#FFCDD2"
        android:padding="4dp"
        android:text="NEW"
        android:textSize="12sp" />

</LinearLayout>
```

---

## 3부 · 20–45분 예제 3 — 카드 세 장

첫 카드를 완성해 실행한 뒤, 카드 `<LinearLayout`부터 `</LinearLayout>`까지 복사해 두 번 붙이고 아래 표대로 바꿉니다.

| 카드 | 사진 글자 | 이름 | 상태 글 | 배지 |
|---|---|---|---|---|
| 1 | `홍` | `홍길동` | `오늘도 화이팅` | 보임 |
| 2 | `김` | `김철수` | `회의 중` | `android:visibility="gone"` |
| 3 | `이` | `이영희` | `주말까지 휴가입니다. 급한 일은 메일로 보내 주세요.` | 보임 |

- 셋째 카드의 긴 상태 글은 글 칸 안에서 두 줄로 접힙니다. 글 칸의 폭이 weight로 정해져 있어 배지를 밀어내지 않습니다.
- 둘째 카드는 배지가 `gone`이라 자리도 없어지고, 글 칸이 그만큼 넓어집니다.

---

## 3부 · 20–45분 예제 3 — 결과

```text
+------------------------------------------------
| [홍]  홍길동                            [NEW]
|       오늘도 화이팅
+------------------------------------------------
| [김]  김철수
|       회의 중
+------------------------------------------------
| [이]  이영희                            [NEW]
|       주말까지 휴가입니다. 급한 일은 메일로 보
|       내 주세요.
+------------------------------------------------
```

- **바꿔 보기**: 첫 카드 글 칸의 `layout_width`를 `wrap_content`로 바꾸고 `layout_weight` 줄을 지웁니다. 배지가 어디로 갈지 예상합니다.

---

## 3부 · 45–55분 — 전체 정리: 속성 한 장

| 속성 | 하는 일 | 블록 |
|---|---|---|
| `orientation` | 자식을 가로·세로로, 넣은 순서대로 | 1, 2 |
| `layout_width` · `layout_height` | `wrap_content` 내용만큼, `dp` 고정, `match_parent` 부모만큼, `0dp` weight가 정함 | 1, 2, 4 |
| `padding` · `layout_margin` | 테두리 안쪽(칠해짐) · 바깥쪽 | 3 |
| `layout_weight` | 남는 공간을 비율대로 | 4, 5, 6 |
| `weightSum` | 부모의 전체 몫 | 6 |
| `gravity` | 내 안의 글자·자식 전체의 위치 | 7 |
| `layout_gravity` | 부모 안에서 나의 위치, 쌓는 방향과 다른 방향만 | 8 |
| `visibility` | `visible` · `invisible`(자리 남음) · `gone`(자리 없음) | 9 |

---

## 3부 · 45–55분 — 자주 하는 실수

| 증상 | 원인 |
|---|---|
| View가 화면에 안 보인다 | 크기를 `0dp`로 두고 weight를 빠뜨렸다. 또는 쌓는 방향과 0dp 방향이 다르다 |
| 칸이 똑같이 나뉘지 않는다 | weight를 줬지만 크기가 `0dp`가 아니라 `wrap_content`다 |
| `layout_gravity`가 듣지 않는다 | 부모가 쌓는 방향과 같은 방향을 요청했다 |
| 세로 weight가 듣지 않는다 | 부모 높이가 `wrap_content`라 나눌 높이가 없다 |
| 바깥 틀 padding이 듣지 않는다 | 템플릿 코드가 바깥 틀(`@+id/main`) padding을 다시 정한다 |
| 앱이 실행하자마자 꺼진다 | `ScrollView`에 자식을 둘 이상 넣었다 |
| `Unresolved reference` 빌드 오류 | 바깥 틀의 `android:id="@+id/main"`을 지웠다 |

---

## 3부 · 55–60분 — 확인과 제출

- [ ] 블록 10개와 예제 3개가 제목과 함께 차례로 보이고, 화면을 위아래로 스크롤할 수 있습니다.
- [ ] 예제 1의 입력칸에 글자를 입력할 수 있고, 비밀번호는 점으로 보입니다.
- [ ] 예제 2의 버튼 16개가 네 줄로 놓이고, 한 줄의 버튼 네 개가 같은 폭입니다.
- [ ] 예제 3의 카드 세 장 중 둘째 카드만 배지가 없습니다.
- [ ] 바꿔 보기 표 13줄의 예상과 실제를 모두 적었습니다.

제출: 예제 1·2·3이 보이는 화면 캡처 세 장과 `activity_main.xml`

---

## 더 해 보기

먼저 끝난 학생은 실습지의 더 해 보기를 합니다.

1. 예제 2의 연산 버튼 `÷ × − + =`에 `android:backgroundTint="#FF9800"`을 넣어 색 바꾸기
2. 예제 2의 마지막 줄을 `0` `.` `=` 세 버튼으로 바꾸고 `0`을 두 칸 폭으로 만들기
3. 예제 3에 넷째 카드를 더하고, 상태 글을 `gone`으로 만들어 이름만 보이게 하기
4. 예제 1의 링크 줄 사이에 `|` 글자를 넣고, 링크 줄 전체를 상자 가운데로 옮기기(힌트: 블록 8)
5. 에뮬레이터를 가로로 돌려 보고 블록과 예제가 어떻게 바뀌는지 한 문장으로 적기
