[15주차 안내](README.md) · [English](question_bank_W_en.md)

# 서술형 문제은행 W — 1~7주차와 LinearLayout 특강

1~7주차와 [LinearLayout UI 특강](../../specials/ui_linear_layout/README.md) 범위의 서술형 문항 13개다. 시험 문항은 이 문제은행에서 낸다. 출제 문항 수, 시간, 제출 방법은 공지로 알린다. 8주차는 시험 주라 문항이 없다. 문항마다 ①②③을 모두 쓴다. 항목마다 5점, 문항당 15점이다. 모범 답안과 채점 요소는 공개하지 않는다.

## 답안 쓰는 법

- 시험은 오픈북이고 AI 도구를 쓸 수 있다. 다른 사람과 대화하거나 화면·파일을 주고받는 것만 금지한다.
- 답은 자기 말로 쓴다. 점수는 정답을 아는지보다 왜 그렇게 되는지를 얼마나 잘 설명하는지로 매긴다.
- ③의 예제는 직접 만들거나 수업 예제의 이름·값을 바꿔 쓴다. 코드는 핵심 줄만(5~20줄) 쓰고, 줄마다 또는 덩어리마다 하는 일을 적는다. 예제의 어느 부분이 ①②의 설명에 해당하는지 짚는다.

## W01. val과 var, 문자열 템플릿 (1주차)

**문제.** Kotlin의 `val`과 `var`를 설명하고, 예제를 만들어 설명하시오. 다음을 쓰시오.  
① `val`과 `var`의 차이와, 각각 어떤 값에 쓰는지  
② 문자열 안에 쓴 `$변수이름`이 하는 일  
③ 예제: 학번·이름·점수를 변수에 담고, 점수가 60 이상이면 "합격", 아니면 "불합격"을 함께 출력하는 `main` 코드와 줄마다 하는 일  

## W02. 화면 파일과 코드 파일 (2주차)

**문제.** Android 앱 화면을 만드는 두 파일 `activity_main.xml`과 `MainActivity.kt`를 설명하고, 예제를 만들어 설명하시오. 다음을 쓰시오.  
① 두 파일이 각각 맡는 일과, 두 파일을 이어 주는 코드  
② XML의 `android:id`와 Kotlin의 `findViewById`가 이어지는 방법  
③ 예제: 버튼을 누를 때마다 숫자가 1씩 늘어나는 카운터의 XML(TextView, Button)과 Kotlin 코드, 그리고 버튼을 눌렀을 때 일어나는 순서  

## W03. Activity 생명주기와 화면 회전 (3주차)

**문제.** Activity 생명주기를 설명하고, 화면을 돌려도 숫자가 남는 예제를 만들어 설명하시오. 다음을 쓰시오.  
① 앱을 실행할 때와 홈 버튼을 누를 때 불리는 생명주기 콜백(순서대로)  
② 화면을 돌리면 카운터 숫자가 0으로 돌아가는 이유  
③ 예제: `onSaveInstanceState`로 숫자를 저장하고 `onCreate`에서 되살리는 코드와 줄마다 하는 일  

## W04. Intent로 두 번째 화면 열기 (4주차)

**문제.** Intent로 다른 화면을 여는 방법을 설명하고, 예제를 만들어 설명하시오. 다음을 쓰시오.  
① 명시적 Intent가 무엇인지와 `startActivity`가 하는 일  
② `putExtra`와 `getStringExtra`로 값을 넘기는 방법  
③ 예제: 첫 화면에서 입력한 이름을 두 번째 화면에 "안녕하세요, (이름)님"으로 보여 주고 [뒤로] 버튼으로 돌아오는 코드와 설명  

## W05. Fragment (4주차)

**문제.** Fragment가 무엇인지 설명하고, 적당한 예제를 만들어 설명하시오. 다음을 쓰시오.  
① Fragment의 뜻과 Activity와의 관계  
② Fragment를 쓰면 좋은 화면의 예 한 가지와 그 이유  
③ 예제: Activity 하나 안에서 Fragment 두 개를 버튼으로 바꿔 보여 주는 화면의 구성(그림이나 XML)과 코드, 그리고 동작 설명  

## W06. 메인 스레드와 ANR (5주차)

**문제.** 메인 스레드와 ANR을 설명하고, 화면이 멈추지 않는 예제를 만들어 설명하시오. 다음을 쓰시오.  
① 메인 스레드가 하는 일  
② 버튼 리스너 안에서 `Thread.sleep(5000)`으로 5초를 기다리면 생기는 일과 그 이유  
③ 예제: 5초 걸리는 일을 다른 스레드에 맡기고, 끝나면 화면에 "검색 완료"를 보여 주는 코드와 설명  

## W07. 코루틴과 delay (6주차)

**문제.** 코루틴을 설명하고, 카운트다운 예제를 만들어 설명하시오. 다음을 쓰시오.  
① `lifecycleScope.launch { }`와 `delay(1000)`이 하는 일  
② `delay`와 `Thread.sleep`의 차이  
③ 예제: 5부터 1까지 1초마다 숫자를 바꿔 보여 주는 카운트다운과 [중지] 버튼의 코드와 설명  

## W08. ViewModel (7주차)

**문제.** ViewModel을 설명하고, 화면을 돌려도 값이 남는 예제를 만들어 설명하시오. 다음을 쓰시오.  
① 화면을 돌리면 Activity에 둔 값과 `lifecycleScope`의 코루틴이 사라지는 이유  
② ViewModel이 화면 회전에도 남는 이유와 `by viewModels()`로 받는 이유  
③ 예제: 카운터 숫자(또는 카운트다운)를 ViewModel에 두어 회전해도 이어지게 하는 코드와 설명  

## W09. LinearLayout의 방향과 크기 (LinearLayout 특강 블록 1·2)

**문제.** LinearLayout이 View를 쌓는 방법과 크기를 정하는 방법을 설명하고, 예제를 만들어 설명하시오. 다음을 쓰시오.  
① `orientation`의 `horizontal`과 `vertical`  
② `wrap_content`, `match_parent`, 고정 `dp`의 차이와, 글자 크기에는 `sp`를 쓰는 이유  
③ 예제: 맨 위에 제목 한 줄, 그 아래에 버튼 세 개를 가로로 놓은 화면의 XML과, 쓴 크기 속성마다 고른 이유  

## W10. padding과 margin (LinearLayout 특강 블록 3, 예제 1)

**문제.** padding과 margin을 설명하고, 로그인 화면 예제를 만들어 설명하시오. 다음을 쓰시오.  
① `padding`과 `layout_margin`의 차이(테두리를 기준으로 어디가 비는지, 배경색이 칠해지는지)  
② 한쪽만 주는 속성(`paddingStart`, `layout_marginTop` 등)과, 왼쪽·오른쪽 대신 `Start`·`End`를 쓰는 이유  
③ 예제: 제목, 입력칸 두 개, 버튼으로 된 로그인 화면에서 상자 안쪽 여백과 칸 사이 간격을 주는 XML과 설명  

## W11. layout_weight와 0dp (LinearLayout 특강 블록 4·5·6, 예제 2)

**문제.** `layout_weight`를 설명하고, 계산기 숫자판 예제를 만들어 설명하시오. 다음을 쓰시오.  
① `layout_weight`가 나누는 것과 나누는 방법  
② 쌓는 방향의 크기를 `0dp`로 두는 이유(`wrap_content`일 때와 무엇이 다른지)  
③ 예제: 계산기 숫자판 한 줄(버튼 네 개가 같은 폭)의 XML과, 그중 한 버튼만 두 배 폭으로 만드는 방법  

## W12. gravity와 layout_gravity (LinearLayout 특강 블록 7·8)

**문제.** `gravity`와 `layout_gravity`의 차이를 설명하고, 예제를 만들어 설명하시오. 다음을 쓰시오.  
① `gravity`와 `layout_gravity`가 각각 누구의 무엇을 옮기는지  
② 세로 LinearLayout 안의 자식이 `layout_gravity`로 옮길 수 있는 방향과 없는 방향, 그 이유  
③ 예제: 세로 LinearLayout 안에 가운데 정렬된 제목 하나와 오른쪽 끝에 붙은 버튼 하나를 놓는 XML과 설명  

## W13. visibility와 LinearLayout 겹치기 (LinearLayout 특강 블록 9·10, 예제 3)

**문제.** `visibility`와 LinearLayout을 겹쳐 쓰는 방법을 설명하고, 프로필 카드 예제를 만들어 설명하시오. 다음을 쓰시오.  
① `visible`, `invisible`, `gone`의 차이  
② LinearLayout 안에 LinearLayout을 넣는 이유  
③ 예제: 프로필 카드 한 장(왼쪽 사진 자리, 가운데 이름·상태 두 줄, 오른쪽 배지)의 XML 구조와, 배지를 숨길 때 `invisible`과 `gone` 중 무엇을 쓸지와 그 이유  
