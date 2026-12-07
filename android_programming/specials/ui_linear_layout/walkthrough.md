# UI 특강 따라하기 — LinearLayout 블록 10개와 응용 예제 3개

스크롤되는 화면 하나에 블록을 차례로 쌓는다. 블록 하나를 넣을 때마다 실행해서 결과를 확인하고, 바꿔 보기 한 줄을 한 뒤 원래대로 되돌리고 다음 블록으로 넘어간다. 부가 끝날 때마다 그 부의 블록을 모아 응용 예제를 하나씩 만든다.

- 고치는 파일은 `activity_main.xml` 하나다. `MainActivity.kt`는 템플릿이 만든 그대로 둔다.
- 각 단계의 코드는 [완성 예제](examples/activity_main.xml)에서 그대로 잘라 온 것이다. 들여쓰기까지 같으므로 복사해 붙여도 된다.
- 결과 설명의 숫자(dp)는 이 수업 에뮬레이터(화면 폭 411dp, 420dpi) 기준이다. 폰이 다르면 숫자는 달라도 비율과 배치는 같다.
- 바꿔 보기는 실행하기 전에 [실습지](lab.md#4-바꿔-보기-표) 표에 예상을 먼저 적는다. 결과는 여기에 적지 않았다.
- Android Studio와 에뮬레이터는 실습실 PC에 설치된 것을 사용하며, 버전은 수업 공지를 따른다.

## 1부 — 쌓기, 크기, 여백 그리고 로그인 화면

### 1. 새 프로젝트 만들기

1. Android Studio에서 **File › New › New Project**를 누른다.
2. **Phone and Tablet**에서 **Empty Views Activity**를 고르고 **Next**를 누른다.
3. Name에 `LinearLayoutLab`을 쓰고 Language는 **Kotlin**으로 둔다. Package name은 `com.example.linearlayoutlab`으로 자동으로 채워진다. 나머지 칸은 [1주차 따라하기](../../weeks/week01_android_kotlin/walkthrough.md#1-새-프로젝트-만들기)와 같게 두고 **Finish**를 누른다.
4. 아래쪽 진행 표시(Gradle 동기화)가 끝날 때까지 기다린 뒤 **Run ▶**을 누른다. 에뮬레이터에 `Hello World!`가 보이면 성공이다.

**Empty Activity**가 아니라 **Empty Views Activity**를 고른다. Empty Activity는 화면을 Kotlin 코드(Compose)로 그리는 템플릿이라 `activity_main.xml`이 생기지 않는다.

### 2. 화면을 만드는 두 파일

| 파일 | 하는 일 | 이번 특강 |
|---|---|---|
| `app › res › layout › activity_main.xml` | 화면에 무엇을 어떻게 놓을지 적는다 | 이 파일만 고친다 |
| `app › kotlin+java › com.example.linearlayoutlab › MainActivity.kt` | 앱이 시작될 때 할 일을 적는다 | 그대로 둔다 |

`MainActivity.kt` 안의 `setContentView(R.layout.activity_main)` 줄이 `activity_main.xml`을 읽어 화면으로 만든다. 파일 이름 `activity_main`이 코드에서는 `R.layout.activity_main`이 된다. 그래서 XML 파일 이름을 바꾸면 이 줄도 함께 바꿔야 한다. 이번 특강에서는 이름을 바꾸지 않는다.

### 3. XML 읽는 법

화면 XML은 **태그**와 **속성**으로 이루어진다.

```xml
<LinearLayout
    android:layout_width="match_parent"
    android:orientation="vertical">

    <TextView
        android:text="A" />

</LinearLayout>
```

- `<LinearLayout`처럼 꺾쇠 `<` 뒤에 이름을 쓴 것이 태그다. 태그 이름이 곧 View의 종류다.
- 태그 안의 `android:layout_width="match_parent"`처럼 `이름="값"`으로 쓴 것이 속성이다. 값은 항상 큰따옴표로 감싼다.
- 속성 이름 앞의 `android:`는 Android가 정한 속성이라는 표시다. 파일 맨 위 태그의 `xmlns:android="..."` 줄이 이 표시를 쓸 수 있게 해 준다.
- 안에 다른 태그를 넣는 태그는 `>`로 열고 `</LinearLayout>`처럼 같은 이름으로 닫는다. 안에 아무것도 넣지 않는 태그는 `/>`로 한 번에 닫는다.
- 태그 안에 들어 있는 태그를 **자식**, 감싼 태그를 **부모**라고 한다. 위 코드에서 TextView는 LinearLayout의 자식이다. 자식이 어디에 어떻게 놓일지는 부모가 정한다.
- `<!-- ... -->`는 주석이다. 화면에 나오지 않는다.

위 코드는 읽는 법을 보이려고 속성을 줄인 것이라 그대로 실행하지 않는다. 실제 View에는 `layout_width`와 `layout_height`가 반드시 있어야 한다.

### 4. Code·Split·Design 보기

`activity_main.xml`을 열면 편집기 오른쪽 위에 **Code**, **Split**, **Design** 버튼이 있다.

| 보기 | 보이는 것 | 쓰는 때 |
|---|---|---|
| Code | XML 글자만 | 코드를 입력할 때 |
| Split | XML과 미리보기를 나란히 | 입력하면서 결과를 바로 볼 때 |
| Design | 미리보기, 속성 창, Component Tree | 화면 구조와 부모·자식 관계를 볼 때 |

- Split 보기에서 XML의 태그 줄에 커서를 두면 미리보기에서 그 View에 선택 테두리가 생긴다. 미리보기에서 View를 누르면 XML의 해당 태그로 커서가 간다.
- Design 보기 왼쪽 아래의 **Component Tree**는 부모·자식 관계를 나무 모양으로 보여 준다. 블록 10과 예제 3처럼 LinearLayout을 겹칠 때 구조를 확인하기 좋다.
- 미리보기는 에뮬레이터와 조금 다를 수 있다. 최종 확인은 항상 **Run ▶**으로 한다.

### 5. 스크롤 틀 만들기

`activity_main.xml`을 열고 **Code**를 누른다. 내용을 모두 지우고 아래 코드를 넣은 뒤 실행한다.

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

실행하면 빈 화면이 나온다. 오류 없이 실행되면 성공이다.

- `ScrollView`는 내용이 화면보다 길면 위아래로 스크롤하게 해 준다. 완성하면 이 화면은 에뮬레이터 화면 여섯 장 정도 길이가 된다.
- `ScrollView`는 자식을 **하나만** 가질 수 있다. 그래서 세로 LinearLayout 하나를 자식으로 두고, 블록은 모두 이 안쪽 LinearLayout에 넣는다. `ScrollView` 바로 아래에 둘째 View를 넣으면 앱이 실행하자마자 꺼지고 Logcat에 `ScrollView can host only one direct child`가 찍힌다.
- 안쪽 LinearLayout의 높이는 `wrap_content`다. 블록을 넣을수록 길어지고, 화면보다 길어지면 스크롤된다.
- 화면 가장자리 여백 `padding="16dp"`는 `ScrollView`가 아니라 안쪽 LinearLayout에 둔다. `ScrollView`의 padding은 템플릿 코드가 덮어쓴다([21단계](#21-템플릿-코드는-그대로-둔다)).
- `android:id="@+id/main"`은 지우지 않는다. `MainActivity.kt`가 이 이름으로 바깥 틀을 찾는다.

### 6. 블록 제목 붙이는 법

블록과 예제마다 주석 한 줄과 제목 TextView를 먼저 넣는다. 블록 1의 제목은 아래와 같다.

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

- 주석 `<!-- 블록 1: ... -->`은 화면에 나오지 않는다. 파일이 길어진 뒤 블록을 찾는 표시가 된다.
- 다음 블록부터는 이 두 부분을 복사해 번호와 글자만 바꾼다.
- `layout_marginTop="24dp"`가 블록과 블록 사이를 띄운다. margin은 블록 3에서 자세히 다룬다.
- 블록 코드는 `<!-- 블록을 여기에 차례로 넣는다 -->` 주석 자리, 곧 안쪽 `</LinearLayout>` 바로 위에 이어 붙인다. 처음 블록을 넣을 때 이 주석은 지운다.

### 7. 블록 1: 가로로 쌓기와 크기

제목과 함께 아래 코드를 넣고 실행한다.

```xml
        <!-- 블록 1: 가로로 쌓기와 크기 -->
        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="24dp"
            android:text="1. 가로로 쌓기와 크기"
            android:textSize="20sp"
            android:textStyle="bold" />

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

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:background="#C8E6C9"
                android:text="BBBB"
                android:textSize="24sp" />

            <TextView
                android:layout_width="100dp"
                android:layout_height="wrap_content"
                android:background="#BBDEFB"
                android:text="100dp"
                android:textSize="24sp" />

        </LinearLayout>
```

회색 줄 왼쪽부터 분홍 `A`, 초록 `BBBB`, 파란 `100dp` 상자가 붙어 있고, 오른쪽에 회색이 남는다.

| View | `layout_width` | 실제 폭 | 이유 |
|---|---|---|---|
| 분홍 `A` | `wrap_content` | 약 16dp | 글자 `A`만큼 |
| 초록 `BBBB` | `wrap_content` | 약 59dp | 글자 `BBBB`만큼 |
| 파란 `100dp` | `100dp` | 100dp | 글자와 상관없이 적은 값 |
| 회색 줄 | `match_parent` | 379dp | 부모(안쪽 LinearLayout)의 폭. 화면 411dp에서 양쪽 padding 16dp를 뺀 값 |

- `orientation="horizontal"`이므로 넣은 순서대로 왼쪽부터 놓인다. LinearLayout은 자리가 모자라도 다음 줄로 넘어가지 않는다.
- `layout_width`와 `layout_height`는 모든 View에 반드시 적는다. 빠뜨리면 빌드 오류가 난다.
- 상자에 배경색을 칠한 이유는 View가 차지한 넓이를 눈으로 보기 위해서다. 크기 속성을 공부할 때 쓰기 좋은 방법이다.

**dp와 sp.** 화면의 점 하나가 px다. 폰마다 같은 넓이에 들어 있는 px 수(밀도, dpi)가 달라서, px로 크기를 정하면 폰마다 실제 크기가 달라진다. dp는 `px = dp × (dpi ÷ 160)`으로 바꿔 그리는 단위라 어느 폰에서나 비슷한 실제 크기로 보인다. 이 수업 에뮬레이터는 420dpi라 1dp가 2.625px이고, 폭 1080px 화면은 약 411dp다. 글자 크기는 sp로 쓴다. sp는 dp와 같지만 사용자가 설정에서 글자 크기를 키우면 함께 커진다.

바꿔 보기: 회색 줄의 `orientation`을 `vertical`로 바꾼다.

### 8. 블록 2: 세로로 쌓기와 match_parent

```xml
        <!-- 블록 2: 세로로 쌓기와 match_parent -->
        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="24dp"
            android:text="2. 세로로 쌓기와 match_parent"
            android:textSize="20sp"
            android:textStyle="bold" />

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

            <TextView
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:background="#C8E6C9"
                android:text="match_parent"
                android:textSize="20sp" />

            <TextView
                android:layout_width="200dp"
                android:layout_height="60dp"
                android:background="#BBDEFB"
                android:text="200dp × 60dp"
                android:textSize="20sp" />

        </LinearLayout>
```

회색 세로 줄 안에 세 상자가 위에서 아래로 쌓인다.

| View | 폭 | 높이 |
|---|---|---|
| 분홍 `wrap_content` | 약 121dp (글자만큼) | 글자만큼 |
| 초록 `match_parent` | 379dp (회색 줄 전체) | 글자만큼 |
| 파랑 `200dp × 60dp` | 200dp | 60dp |

- 세로 줄에서는 위아래 자리가 쌓는 순서로 정해지고, 폭은 자식마다 따로 정한다.
- `match_parent`는 "부모만큼"이다. 부모의 크기가 먼저 정해져 있어야 그만큼을 쓸 수 있다. 여기서는 회색 줄이 `match_parent`라 화면 폭에서 정해진다.
- 파랑 상자의 높이 `60dp`처럼 높이도 고정할 수 있다. 글자보다 크면 남는 자리는 배경색으로 칠해진다.
- 회색 줄의 높이는 `wrap_content`라 세 상자 높이를 더한 만큼이다.

바꿔 보기: 회색 세로 줄의 `layout_width`를 `wrap_content`로 바꾼다. 부모가 "내용에 맞춤"이 되면 "부모만큼"인 초록 상자가 어떻게 될지 예상한다.

### 9. 블록 3: padding과 margin

```xml
        <!-- 블록 3: padding과 margin -->
        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="24dp"
            android:text="3. padding과 margin"
            android:textSize="20sp"
            android:textStyle="bold" />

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

분홍 상자는 글자 둘레 24dp까지 분홍으로 커지고, 초록 상자는 글자에 딱 맞은 채 둘레에 회색 틈이 생긴다.

| 속성 | 여백의 위치 | 배경색 | View의 크기 |
|---|---|---|---|
| `android:padding` | 테두리 안쪽: 테두리와 글자 사이 | 칠해진다 | 커진다 |
| `android:layout_margin` | 테두리 바깥쪽: 부모나 옆 View와의 거리 | 칠해지지 않는다(부모 색이 보인다) | 그대로 |

- padding은 View 자신의 속성이고, margin은 `layout_`으로 시작하는 속성이다. `layout_`으로 시작하는 속성은 부모에게 하는 요청이다. margin은 "내 둘레를 비워 달라"는 요청이다.
- 초록 상자의 오른쪽 24dp도 비어 있지만, 원래 남는 회색 자리와 섞여 눈에 띄지 않는다.
- 한쪽에만 줄 수도 있다. `paddingTop`·`paddingBottom`·`paddingStart`·`paddingEnd`, `layout_marginTop`·`layout_marginBottom`·`layout_marginStart`·`layout_marginEnd`다. 좌우 둘 다는 `paddingHorizontal`·`layout_marginHorizontal`, 위아래 둘 다는 `paddingVertical`·`layout_marginVertical`이다.
- 왼쪽·오른쪽 대신 `Start`·`End`를 쓴다. 오른쪽에서 왼쪽으로 읽는 언어(아랍어 등)로 바꾸면 자동으로 뒤집힌다.

바꿔 보기: 초록 상자의 `android:layout_margin="24dp"`를 `android:padding="24dp"`로 바꾼다.

### 10. 예제 1: 로그인 화면

1부의 세 블록을 모아 로그인 화면을 만든다.

```text
+------------------------------------
| 로그인
| [아이디                        ]
| [비밀번호                      ]
| [            로그인            ]
| 아이디 찾기   회원가입
+------------------------------------
```

| 부분 | View와 속성 | 블록 |
|---|---|---|
| 회색 틀 | 세로 LinearLayout, padding 16dp | 2, 3 |
| 제목 `로그인` | TextView, 28sp, 굵게 | |
| 입력칸 두 개 | EditText, 폭 `match_parent`, 칸 사이 `layout_marginTop` | 2, 3 |
| 버튼 | Button, 폭 `match_parent`, 높이 56dp | 2 |
| 링크 줄 | 가로 LinearLayout 안에 TextView 두 개, 글자만큼(`wrap_content`) | 1 |

새로 쓰는 View는 **EditText**다. 글자를 입력받는 칸이며, 누르면 키보드가 올라온다.

| 속성 | 하는 일 |
|---|---|
| `android:hint` | 칸이 비어 있을 때 흐리게 보이는 안내 글자. 입력을 시작하면 사라진다 |
| `android:inputType="text"` | 일반 글자 키보드 |
| `android:inputType="textPassword"` | 입력한 글자를 점으로 가린다 |

```xml
        <!-- 예제 1: 로그인 화면 -->
        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="24dp"
            android:text="예제 1. 로그인 화면"
            android:textSize="20sp"
            android:textStyle="bold" />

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

            <EditText
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="16dp"
                android:hint="아이디"
                android:inputType="text" />

            <EditText
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="8dp"
                android:hint="비밀번호"
                android:inputType="textPassword" />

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

                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:padding="8dp"
                    android:text="회원가입" />

            </LinearLayout>

        </LinearLayout>
```

- 바깥 상자는 세로 LinearLayout이고 `padding="16dp"`라서 안의 View가 상자 테두리에서 16dp 떨어진다(블록 3).
- 입력칸 두 개와 버튼은 폭이 `match_parent`라서 상자의 안쪽 폭을 꽉 채운다(블록 2).
- 칸 사이 간격은 `layout_marginTop`으로 준다. 제목 아래 16dp, 두 입력칸 사이 8dp, 버튼 위 16dp다(블록 3).
- 아래 링크 줄은 가로 LinearLayout이다. 두 TextView가 글자만큼(`wrap_content`) 왼쪽부터 놓인다(블록 1). 각 TextView의 padding 8dp는 누를 수 있는 자리를 글자보다 넓혀 손가락으로 누르기 쉽게 한다.
- EditText 아래에 노란 경고(autofillHints)가 보일 수 있다. 자동 완성 기능에 쓸 정보를 적으라는 경고이며, 실행에는 문제가 없다.
- 버튼은 눌러도 아무 일도 하지 않는다. 버튼 동작은 Kotlin 코드가 맡는 일이라 이번 특강의 범위가 아니다.

실행한 뒤 아이디 칸을 눌러 글자를 입력해 본다. 비밀번호 칸에 입력한 글자는 점으로 보인다.

바꿔 보기: 로그인 버튼의 `layout_width`를 `wrap_content`로 바꾼다.

## 2부 — weight, gravity, layout_gravity 그리고 계산기 숫자판

### 11. 블록 4: weight로 나누기

```xml
        <!-- 블록 4: weight로 나누기 -->
        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="24dp"
            android:text="4. weight로 나누기"
            android:textSize="20sp"
            android:textStyle="bold" />

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="8dp"
            android:background="#EEEEEE"
            android:orientation="horizontal">

            <TextView
                android:layout_width="0dp"
                android:layout_height="wrap_content"
                android:layout_weight="1"
                android:background="#FFCDD2"
                android:text="1"
                android:textSize="24sp" />

            <TextView
                android:layout_width="0dp"
                android:layout_height="wrap_content"
                android:layout_weight="1"
                android:background="#C8E6C9"
                android:text="1"
                android:textSize="24sp" />

            <TextView
                android:layout_width="0dp"
                android:layout_height="wrap_content"
                android:layout_weight="2"
                android:background="#BBDEFB"
                android:text="2"
                android:textSize="24sp" />

        </LinearLayout>
```

세 상자가 회색 줄을 빈틈없이 채운다. 폭은 약 95dp, 95dp, 190dp이고 파란 상자가 줄의 절반이다.

LinearLayout은 자식 크기를 두 번에 나눠 정한다.

1. weight가 없는 자식, 그리고 weight가 있어도 `0dp`가 아닌 크기를 먼저 잰다.
2. 부모 크기에서 1번 크기를 모두 뺀 **남는 공간**을 weight 비율대로 나눠 준다.

```text
남는 폭 = 부모 폭 − (먼저 잰 크기의 합)
내 몫 = 남는 폭 × (내 weight ÷ weight 합)

부모 379dp, 세 상자 모두 0dp, weight 1 · 1 · 2
남는 폭 = 379 − 0 = 379dp
몫 = 379 × 1/4, 379 × 1/4, 379 × 2/4 = 약 95dp, 95dp, 190dp
```

- 가로 줄에서 weight가 나누는 것은 폭이다. 그래서 `layout_width`를 `0dp`로 비워 두고 weight로 정하게 한다.
- weight 숫자는 비율이다. `1, 1, 2`와 `2, 2, 4`와 `0.5, 0.5, 1`은 같은 결과다.
- 화면 폭이 다른 폰에서도 1:1:2가 유지된다. 고정 dp로는 이렇게 할 수 없다.

바꿔 보기: 파란 상자의 `android:layout_weight="2"` 줄을 지운다. 폭이 `0dp`인 채로 weight가 없어지면 어떻게 될지 예상한다.

### 12. 블록 5: 0dp와 wrap_content의 차이

```xml
        <!-- 블록 5: 0dp와 wrap_content의 차이 -->
        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="24dp"
            android:text="5. 0dp와 wrap_content의 차이"
            android:textSize="20sp"
            android:textStyle="bold" />

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="8dp"
            android:background="#EEEEEE"
            android:orientation="horizontal">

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

        </LinearLayout>

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="8dp"
            android:background="#EEEEEE"
            android:orientation="horizontal">

            <TextView
                android:layout_width="0dp"
                android:layout_height="wrap_content"
                android:layout_weight="1"
                android:background="#FFCDD2"
                android:text="A"
                android:textSize="24sp" />

            <TextView
                android:layout_width="0dp"
                android:layout_height="wrap_content"
                android:layout_weight="1"
                android:background="#C8E6C9"
                android:text="AAAAAAAAAA"
                android:textSize="24sp" />

        </LinearLayout>
```

두 줄 모두 weight는 1:1인데, 첫째 줄은 초록 상자가 훨씬 넓고 둘째 줄은 두 상자의 폭이 같다.

weight는 **남는** 공간만 나눈다. 처음 크기가 `wrap_content`이면 글자 폭을 먼저 갖고, 남는 공간을 그 위에 더 받는다.

```text
부모 379dp, 상자 두 개 모두 weight 1
글자 폭: A = 16dp, AAAAAAAAAA = 157dp

첫째 줄 (wrap_content)
  남는 폭 = 379 − (16 + 157) = 206dp, 각자 103dp씩 더 받는다
  A = 16 + 103 = 119dp,  AAAAAAAAAA = 157 + 103 = 260dp

둘째 줄 (0dp)
  남는 폭 = 379 − 0 = 379dp, 각자 절반
  A = 190dp,  AAAAAAAAAA = 190dp
```

- 칸을 **똑같이** 나누려면 `0dp`를 쓴다. 글자 길이와 상관없이 weight 비율이 그대로 폭이 된다. 계산기 버튼, 탭 메뉴가 그런 예다.
- weight가 있는데 크기가 `0dp`가 아니면 Android Studio가 노란 경고(InefficientWeight)를 띄운다. 크기를 두 번 재야 해서 느리다는 뜻이다. 첫째 줄은 차이를 보이려고 일부러 그렇게 썼다.

바꿔 보기: 둘째 줄(0dp) 초록 상자의 글자를 `A` 20개로 바꾼다. 폭이 정해진 칸에 글자가 넘치면 어떻게 될지 예상한다.

### 13. 블록 6: 세로 weight와 weightSum

```xml
        <!-- 블록 6: 세로 weight와 weightSum -->
        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="24dp"
            android:text="6. 세로 weight와 weightSum"
            android:textSize="20sp"
            android:textStyle="bold" />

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

            <TextView
                android:layout_width="match_parent"
                android:layout_height="0dp"
                android:layout_weight="2"
                android:background="#BBDEFB"
                android:text="2"
                android:textSize="24sp" />

        </LinearLayout>
```

높이 200dp인 회색 세로 줄을 분홍 약 67dp, 파랑 약 133dp로 나눈다.

- 세로 LinearLayout에서 weight는 높이를 나눈다. 그래서 자식의 `layout_height`를 `0dp`로 둔다. 계산은 블록 4와 같다. 200 × 1/3과 200 × 2/3이다.
- 나눌 높이가 있어야 한다. 이 블록은 회색 줄 높이를 `200dp`로 정했다. 높이가 `wrap_content`인 부모 안에서는 남는 높이가 없어 세로 weight가 뜻대로 나뉘지 않는다.
- 스크롤 틀의 안쪽 LinearLayout도 높이가 `wrap_content`다. 그래서 블록이나 예제 2의 표시창에 세로 weight로 "남은 높이 전부"를 줄 수 없고, 고정 높이를 쓴다.

**weightSum.** 부모에 `android:weightSum`을 적으면 전체를 몇으로 볼지 정할 수 있다. 적지 않으면 자식 weight의 합(여기서는 3)이 전체다. 합보다 큰 값을 적으면 남는 몫만큼 빈칸이 생긴다.

바꿔 보기: 회색 세로 줄에 `android:weightSum="6"`을 넣는다. 두 상자의 높이와 빈칸을 dp로 예상해 본다.

### 14. 블록 7: gravity

```xml
        <!-- 블록 7: gravity -->
        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="24dp"
            android:text="7. gravity"
            android:textSize="20sp"
            android:textStyle="bold" />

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

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:background="#FFCDD2"
                android:text="A"
                android:textSize="24sp" />

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:background="#C8E6C9"
                android:text="B"
                android:textSize="24sp" />

        </LinearLayout>
```

위 회색 상자는 글자가 오른쪽 아래에 있고, 아래 회색 줄은 상자 A와 B가 붙은 채 가운데에 있다.

`gravity`는 **내 안의** 내용을 옮긴다. 가로 위치와 세로 위치를 `|`로 이어 쓴다.

```text
top|start                top|center_horizontal          top|end
center_vertical|start    center                         center_vertical|end
bottom|start             bottom|center_horizontal       bottom|end
```

- `center`는 가로·세로 모두 가운데다. 한쪽만 적으면 다른 쪽은 기본값(위, 시작)이다.
- TextView의 `gravity`는 글자를 옮긴다. 위 상자가 그 예다.
- LinearLayout의 `gravity`는 자식 View 전체를 한 덩어리로 옮긴다. 아래 줄이 그 예다. A와 B 사이는 벌어지지 않는다.
- 두 회색 상자 모두 높이가 100dp로 고정이라 위아래로 옮길 자리가 있다. 높이가 `wrap_content`였다면 위아래로는 움직일 자리가 없다.

바꿔 보기: 아래 회색 줄(LinearLayout)의 `gravity`를 `end|bottom`으로 바꾼다.

### 15. 블록 8: layout_gravity

```xml
        <!-- 블록 8: layout_gravity -->
        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="24dp"
            android:text="8. layout_gravity"
            android:textSize="20sp"
            android:textStyle="bold" />

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_gravity="start"
            android:layout_marginTop="8dp"
            android:background="#FFCDD2"
            android:text="start"
            android:textSize="20sp" />

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_gravity="center_horizontal"
            android:layout_marginTop="8dp"
            android:background="#C8E6C9"
            android:text="center_horizontal"
            android:textSize="20sp" />

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_gravity="end"
            android:layout_marginTop="8dp"
            android:background="#BBDEFB"
            android:text="end"
            android:textSize="20sp" />

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="100dp"
            android:layout_marginTop="8dp"
            android:background="#EEEEEE"
            android:orientation="horizontal">

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_gravity="top"
                android:background="#FFCDD2"
                android:text="top"
                android:textSize="20sp" />

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_gravity="center_vertical"
                android:background="#C8E6C9"
                android:text="center_vertical"
                android:textSize="20sp" />

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_gravity="bottom"
                android:background="#BBDEFB"
                android:text="bottom"
                android:textSize="20sp" />

        </LinearLayout>
```

위 세 상자는 위에서 아래로 쌓인 채 가로 위치가 왼쪽·가운데·오른쪽으로 다르다. 아래 회색 줄의 세 상자는 왼쪽부터 놓인 채 세로 위치가 위·가운데·아래로 다르다.

| 속성 | 누가 적나 | 옮기는 것 |
|---|---|---|
| `android:gravity` | 부모(또는 TextView 자신) | 내 안의 글자·자식 전체 |
| `android:layout_gravity` | 자식 | 부모 안에서 나 하나 |

- `layout_gravity`는 부모가 쌓는 방향과 **다른 방향**으로만 작동한다. 세로 LinearLayout 안에서는 위아래 자리가 쌓는 순서로 이미 정해졌으므로 가로 위치(`start`·`center_horizontal`·`end`)만 정할 수 있다. 가로 LinearLayout 안에서는 세로 위치(`top`·`center_vertical`·`bottom`)만 정할 수 있다.
- 부모의 `gravity`는 자식 모두를 한꺼번에 옮기고, 자식의 `layout_gravity`는 자식마다 다른 위치를 줄 수 있다.
- 위 세 상자는 회색 줄 없이 안쪽 세로 LinearLayout에 바로 넣었다. 그래서 위치의 기준은 화면 폭(padding 안쪽)이다.

바꿔 보기: `start` 상자의 `layout_gravity`를 `bottom`으로 바꾼다. 세로 부모 안에서 세로 위치를 요청하면 어떻게 될지 예상한다.

### 16. 예제 2: 계산기 숫자판

2부의 블록을 모아 계산기 숫자판을 만든다. 버튼은 눌러도 아무 일도 하지 않는다.

```text
표시창 TextView     높이 120dp, gravity end|bottom, padding 16dp, margin 4dp
LinearLayout(가로)  높이 72dp   [7] [8] [9] [÷]
LinearLayout(가로)  높이 72dp   [4] [5] [6] [×]
LinearLayout(가로)  높이 72dp   [1] [2] [3] [−]
LinearLayout(가로)  높이 72dp   [C] [0] [=] [+]
버튼 16개: 폭 0dp, weight 1, 높이 match_parent, margin 4dp
```

제목, 표시창, 첫 줄을 먼저 넣고 실행한다.

```xml
        <!-- 예제 2: 계산기 숫자판 -->
        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="24dp"
            android:text="예제 2. 계산기 숫자판"
            android:textSize="20sp"
            android:textStyle="bold" />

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

            <Button
                android:layout_width="0dp"
                android:layout_height="match_parent"
                android:layout_margin="4dp"
                android:layout_weight="1"
                android:text="8" />

            <Button
                android:layout_width="0dp"
                android:layout_height="match_parent"
                android:layout_margin="4dp"
                android:layout_weight="1"
                android:text="9" />

            <Button
                android:layout_width="0dp"
                android:layout_height="match_parent"
                android:layout_margin="4dp"
                android:layout_weight="1"
                android:text="÷" />

        </LinearLayout>
```

아래로 스크롤하면 표시창 아래에 같은 폭의 버튼 네 개가 보인다. 그다음 첫 줄 `<LinearLayout`부터 `</LinearLayout>`까지 복사해 그 아래에 세 번 붙이고, 각 줄의 `android:text`를 아래 표대로 바꾼다.

| 줄 | 버튼 |
|---|---|
| 1줄 | `7` `8` `9` `÷` |
| 2줄 | `4` `5` `6` `×` |
| 3줄 | `1` `2` `3` `−` |
| 4줄 | `C` `0` `=` `+` |

- 버튼 폭은 `0dp` + weight 1이라 한 줄 네 칸이 똑같다(블록 4·5).
- 표시창 글자는 `gravity="end|bottom"`으로 오른쪽 아래에 둔다(블록 7). padding 16dp가 글자를 모서리에서 띄운다(블록 3).
- 표시창 높이는 `120dp`로 정한다. 스크롤 안에서는 세로 weight로 남은 높이를 줄 수 없다(블록 6).
- 표시창의 margin 4dp는 버튼의 margin 4dp와 같아서 표시창과 버튼의 왼쪽·오른쪽 끝선이 맞는다.
- 버튼 높이 `match_parent`는 줄의 높이 72dp를 그대로 쓴다는 뜻이다. 버튼 줄의 높이는 weight로 나누지 않고 72dp로 고정한다. weight 안에 weight를 겹치면 Android Studio가 성능 경고(Nested weights)를 낸다.
- 기호 `÷ × −`는 [완성 예제](examples/activity_main.xml)에서 복사한다. 키보드의 `/`, `*`, `-`로 써도 된다.

바꿔 보기: `7` 버튼의 `layout_weight`를 `2`로 바꾼다.

## 3부 — visibility, 중첩 그리고 프로필 카드

### 17. 블록 9: visibility

```xml
        <!-- 블록 9: visibility: invisible과 gone -->
        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="24dp"
            android:text="9. visibility: invisible과 gone"
            android:textSize="20sp"
            android:textStyle="bold" />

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

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:background="#C8E6C9"
                android:visibility="invisible"
                android:text="B"
                android:textSize="24sp" />

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:background="#BBDEFB"
                android:text="C"
                android:textSize="24sp" />

        </LinearLayout>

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

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:background="#C8E6C9"
                android:visibility="gone"
                android:text="B"
                android:textSize="24sp" />

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:background="#BBDEFB"
                android:text="C"
                android:textSize="24sp" />

        </LinearLayout>
```

두 줄 모두 B가 보이지 않는다. 첫째 줄은 A와 C 사이에 B만큼 빈칸이 있고, 둘째 줄은 A와 C가 붙어 있다.

| `android:visibility` | 화면에 보임 | 자리를 차지함 |
|---|---|---|
| `visible` (기본값) | 예 | 예 |
| `invisible` | 아니요 | 예. 빈자리로 남는다 |
| `gone` | 아니요 | 아니요. 없는 것처럼 다음 View가 당겨진다 |

- `gone`인 View는 weight를 나눌 때도 빠진다.
- 앱에서는 보통 Kotlin 코드로 상황에 따라 바꾼다. 새 글이 있을 때만 `NEW` 표시를 보이거나, 오류가 있을 때만 안내 글자를 보이는 식이다. 이번 특강에서는 XML에 직접 적어 배치가 어떻게 바뀌는지만 본다.

바꿔 보기: 블록 4로 돌아가 파란 상자(weight 2)에 `android:visibility="gone"`을 넣는다. 남은 두 상자가 폭을 어떻게 나눌지 예상한다. 확인한 뒤 되돌린다.

### 18. 블록 10: LinearLayout 안에 LinearLayout

```xml
        <!-- 블록 10: LinearLayout 안에 LinearLayout -->
        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="24dp"
            android:text="10. LinearLayout 안에 LinearLayout"
            android:textSize="20sp"
            android:textStyle="bold" />

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="8dp"
            android:background="#EEEEEE"
            android:orientation="horizontal">

            <TextView
                android:layout_width="64dp"
                android:layout_height="64dp"
                android:background="#FFCDD2"
                android:text="A"
                android:textSize="24sp" />

            <LinearLayout
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:orientation="vertical">

                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="위 줄"
                    android:textSize="20sp" />

                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="아래 줄"
                    android:textSize="20sp" />

            </LinearLayout>

        </LinearLayout>
```

분홍 A 오른쪽에 `위 줄`과 `아래 줄`이 위아래로 놓인다.

```text
회색 가로 LinearLayout
├── TextView       A (64dp × 64dp)
└── LinearLayout   세로
    ├── TextView   위 줄
    └── TextView   아래 줄
```

- LinearLayout은 한 방향으로만 쌓는다. 가로와 세로를 섞으려면 LinearLayout을 겹쳐 넣는다. 바깥은 가로라서 A와 글 칸이 옆으로 놓이고, 안쪽은 세로라서 두 줄이 위아래로 놓인다.
- 가로 줄 안에 세로 줄, 곧 왼쪽 그림과 오른쪽 글 두 줄은 목록 화면 한 칸의 기본 모양이다. 예제 3이 이 모양이다.
- 닫는 태그 `</LinearLayout>`이 두 개다. 안쪽 것을 먼저 닫는다. 들여쓰기를 맞춰 두면 짝을 찾기 쉽다.
- Design 보기의 Component Tree에서 위 나무 모양을 그대로 볼 수 있다.
- 겹치는 단계는 꼭 필요한 만큼만 둔다. 단계가 깊을수록 화면을 그리는 데 시간이 더 걸린다.

바꿔 보기: 안쪽 세로 LinearLayout의 `orientation`을 `horizontal`로 바꾼다.

### 19. 예제 3: 프로필 카드 목록

블록 전체를 모아 메신저 친구 목록 같은 카드 세 장을 만든다.

```text
+------------------------------------------------
| [홍]  홍길동                            [NEW]
|       오늘도 화이팅
+------------------------------------------------
```

| 부분 | 속성 | 블록 |
|---|---|---|
| 카드 | 가로 LinearLayout, padding 12dp, marginTop 8dp | 1, 3 |
| 사진 자리 | 56dp × 56dp 고정, `gravity="center"`로 글자를 가운데 | 1, 7 |
| 글 칸 | 폭 `0dp` + weight 1, 사진과 배지를 놓고 남는 폭 전부 | 4, 5 |
| 글 칸 | `layout_gravity="center_vertical"`, 카드 안에서 세로 가운데 | 8 |
| 글 칸 | `layout_marginStart="12dp"`, 사진과 사이 띄우기 | 3 |
| 글 칸 안 | 세로 LinearLayout에 이름과 상태 글 | 10 |
| 배지 | `layout_gravity="center_vertical"`, 둘째 카드는 `gone` | 8, 9 |

제목과 첫 카드를 넣고 실행한다.

```xml
        <!-- 예제 3: 프로필 카드 목록 -->
        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="24dp"
            android:text="예제 3. 프로필 카드 목록"
            android:textSize="20sp"
            android:textStyle="bold" />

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

            <LinearLayout
                android:layout_width="0dp"
                android:layout_height="wrap_content"
                android:layout_gravity="center_vertical"
                android:layout_marginStart="12dp"
                android:layout_weight="1"
                android:orientation="vertical">

                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="홍길동"
                    android:textSize="18sp"
                    android:textStyle="bold" />

                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="오늘도 화이팅"
                    android:textSize="14sp" />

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

첫 카드가 보이면 카드 `<LinearLayout`부터 `</LinearLayout>`까지(바깥 카드 전체) 복사해 두 번 붙이고 아래 표대로 바꾼다.

| 카드 | 사진 글자 | 이름 | 상태 글 | 배지 |
|---|---|---|---|---|
| 1 | `홍` | `홍길동` | `오늘도 화이팅` | 보임 |
| 2 | `김` | `김철수` | `회의 중` | `android:visibility="gone"` 추가 |
| 3 | `이` | `이영희` | `주말까지 휴가입니다. 급한 일은 메일로 보내 주세요.` | 보임 |

- 셋째 카드의 긴 상태 글은 글 칸 안에서 두 줄로 접힌다. 글 칸의 폭이 weight로 정해져 있어서 글이 길어도 배지를 밀어내지 않는다.
- 둘째 카드는 배지가 `gone`이라 자리도 없어진다. 글 칸이 weight로 남는 폭을 모두 받으므로 그만큼 넓어진다.
- 배지의 `padding="4dp"`는 글자 둘레를 분홍으로 조금 넓힌다(블록 3).
- 이름과 사진 글자는 연습용 값이다.

바꿔 보기: 첫 카드 글 칸의 `layout_width`를 `wrap_content`로 바꾸고 `layout_weight` 줄을 지운다. 배지가 어디로 갈지 예상한다.

### 20. 캡처하고 제출하기

예제 1, 예제 2, 예제 3이 각각 보이도록 스크롤해 캡처한다. 캡처 세 장과 `activity_main.xml`을 수업에서 안내한 곳에 제출한다.
`activity_main.xml`은 Project 창에서 파일을 오른쪽 클릭하고 **Open In › Finder**(Windows는 **Explorer**)를 누르면 폴더에서 찾을 수 있다. 완성본 전체는 [예제 파일](examples/activity_main.xml)과 같다.

### 21. 템플릿 코드는 그대로 둔다

`MainActivity.kt`는 프로젝트를 만들 때 생긴 그대로다. [예제 파일](examples/MainActivity.kt)과 같다.

```kotlin
package com.example.linearlayoutlab

import android.os.Bundle
import androidx.activity.enableEdgeToEdge
import androidx.appcompat.app.AppCompatActivity
import androidx.core.view.ViewCompat
import androidx.core.view.WindowInsetsCompat

class MainActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContentView(R.layout.activity_main)
        ViewCompat.setOnApplyWindowInsetsListener(findViewById(R.id.main)) { v, insets ->
            val systemBars = insets.getInsets(WindowInsetsCompat.Type.systemBars())
            v.setPadding(systemBars.left, systemBars.top, systemBars.right, systemBars.bottom)
            insets
        }
    }
}
```

- `enableEdgeToEdge()`는 앱 화면을 상태 표시줄과 내비게이션 바 뒤까지 넓힌다.
- 그 아래 `ViewCompat...` 부분은 `R.id.main`(바깥 `ScrollView`)의 padding을 상태 표시줄·내비게이션 바 크기로 다시 정한다. 그래서 내용이 시스템 바에 가려지지 않는다.
- 이 코드가 바깥 틀의 padding을 덮어쓰므로, XML에서 `ScrollView`에 `android:padding`을 넣어도 화면이 바뀌지 않는다. 화면 가장자리 여백을 안쪽 LinearLayout의 `padding="16dp"`로 준 이유다.
- 바깥 틀의 `android:id="@+id/main"`을 지우면 이 코드가 바깥 틀을 찾지 못해 `Unresolved reference` 빌드 오류가 난다.

## 오류가 나면

먼저 **빨간 오류**의 첫 줄을 읽는다. 노란 경고는 실행을 막지 않는다.
`android:text` 글자 아래 노란 줄은 글자를 `strings.xml`에 두라는 경고(Hardcoded text)다. 이번 특강에서는 그대로 둔다.
자주 나오는 문제와 확인할 곳은 [실습지의 막혔을 때](lab.md#막혔을-때)에 있다.
