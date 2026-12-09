# 14주차 실습 · 과제 점검과 계획안 발표

[실습 페이지](https://github.com/gbox3d/teaching_repo/tree/main/web_programming/weeks/week14_guestbook_project)

두 차시 모두 설명·시연 30분 뒤 실습 60분이다. 새 저장소 `web-week14`와 정적 서버, `config.json`, `.gitignore`(네 줄)는 수업 전에 준비한다([따라하기 1절](walkthrough.md#1-수업-전-준비)). GitHub 업로드와 Pages 설정은 1일차 수업 뒤에 한다(2일차 발표에서 Pages 주소를 연다). [과제 안내](project_brief.md) · [채점표](rubric.md) · [따라하기](walkthrough.md)

## 1일차 · 설명 30분 뒤 과제 점검 60분

| 시간 | 할 일 | 결과 |
|---|---|---|
| 0–10분 | 정적 서버를 켜고 세 페이지와 방명록 열기, `config.json` 확인 | 방명록 제목 아래 `방명록 태그 · 달빛반`처럼 설정한 태그 |
| 10–25분 | 필수 기능 여섯 가지 점검 | 아래 점검표 |
| 25–40분 | 안 되는 기능을 그 주 예제와 비교해 고치기 | 고친 파일과 남은 문제 |
| 40–50분 | 시연 장면과 버튼·요청 대응표 | 조작 순서표 |
| 50–60분 | 캡처 초안과 계획안 1쪽 초안 | 내일 발표 자료 |

| 필수 기능 | 조작 | 예상 결과 | 됨·안 됨 |
|---|---|---|---|
| 세 페이지와 메뉴 | 메뉴로 세 페이지 이동, DevTools 기기 툴바로 폭 375px | 세 페이지가 열리고 375px에서 메뉴가 세로로 접힘. 홈·내 정보에 교재 문구(`student01`)가 없음 | |
| 홈 버튼 | **인사 바꾸기**, **다크 모드**를 차례로 누름 | 문장과 배경이 바뀌고 클릭 횟수가 오름 | |
| 글 저장 | 별칭과 내용을 넣고 **저장** | 새 글 번호가 보임(POST `201`) | |
| 목록과 새로고침 | **목록 보기**, 새로고침 뒤 다시 **목록 보기** | 방금 저장한 번호와 내용이 다시 보임(GET `200`) | |
| 글 수정 | **수정할 내용**을 쓰고 그 글 옆 **수정** | 같은 번호에 새 내용(PATCH `200`, 수정한 행 하나) | |
| 글 삭제와 재조회 | 그 글 옆 **삭제**, 확인창에서 **확인** | 그 줄만 사라지고 `삭제 확인 · 글 번호` 뒤에 그 번호(DELETE `204`, 같은 번호 GET `[]`) | |

삭제 뒤 같은 번호의 재조회는 사이트가 보낸다. Network 탭에서 DELETE 다음 GET의 응답 `[]`을 확인한다. REST Client로 따로 볼 때는 13주 [삭제 예제](../week13_guestbook_crud/examples/day2/ex04_delete/README.md)의 `requests.http`를 쓴다.

## 2일차 · 설명 30분 뒤 발표 60분

계획안 1쪽과 실행 중인 사이트(localhost와 Pages 주소)를 준비한다. 1인 3분은 발표 2분 30초와 다음 발표자로 화면을 바꾸는 30초다. 60분에 20명이 발표한다. 분반 인원이 더 많으면 발표 길이와 순서는 수업 공지를 따른다. 발표 뒤 받은 의견 한 가지를 계획안에 적는다.

## 제출

1일차에는 점검표와 조작 순서표를 정리한다. 2일차에는 계획안 1쪽을 제출하고 사이트를 열어 발표한다. 15주차 2일차에는 저장소·Pages 주소·README 2차판과 2~3분 시연 영상을 낸다(녹화 방법은 [과제 안내의 시연 영상](project_brief.md#시연-영상)). 계획안 5점과 15주차 최종 제출 15점은 [채점표](rubric.md)를 따른다. 공개 키와 `config.json`·`.env`는 계획안·캡처·영상·저장소에 넣지 않는다.

## 막혔을 때

| 증상 | 확인 |
|---|---|
| 수업 뒤 Pages 주소에 바뀐 화면이 아직 없다 | 배포가 끝난 뒤 반영된다. localhost 화면과 GitHub **Commits** 탭을 남기고 다음 수업 준비 시간에 Pages를 확인한다 |
| 방명록 제목 아래 "같은 폴더의 config.example.json을 config.json으로 복사하고 설정값을 입력하세요." | `config.json`이 없다. localhost에서는 `config.example.json`을 복사해 값을 넣는다. Pages 주소에서는 원래 이렇게 보이며 감점하지 않는다 |
| "config.json의 JSON 문법, API 주소, 공개 키와 방명록 태그를 확인하세요." | `config.json`의 따옴표·쉼표와 세 값을 13주 [설정과 실행](../week13_guestbook_crud/walkthrough.md#2-rest-client와-브라우저-설정)과 비교한다 |
| "글을 저장하지 못했습니다 (HTTP 401)." 또는 "목록을 불러오지 못했습니다 (HTTP 401). 목록 보기를 다시 누르세요." | 공개 키가 틀렸다. `config.json`의 `API_PUBLIC_KEY`를 이번에 배부받은 공개 키와 비교해 고치고 새로고침한다 |
| 수정했는데 "수정된 글이 없습니다. 방명록 태그와 글 번호를 확인하세요." | PATCH가 `200 []`를 돌려줬다. 내 태그에 그 번호의 글이 있는지 **목록 보기**로 확인한다 |
| 다른 학생의 글이 목록에 보인다 | 같은 태그를 쓰면 목록을 공유한다. 따로 쓰려면 `config.json`의 `BOOK_ID`를 바꾸고 새로고침한다 |
| 375px에서 메뉴가 접히지 않는다 | W3.CSS 페이지는 메뉴 링크마다 `w3-mobile` 클래스가 있는지 13주 [완성본 홈](../week13_guestbook_crud/examples/day2/web-week13/index.html)과 비교한다. `styles.css`를 쓰는 페이지는 `@media (max-width: 600px)` 안의 `nav { flex-direction: column; }`을 확인한다 |
| README의 캡처가 깨져 보인다 | `screenshots/` 폴더 이름과 파일 이름의 대소문자, README의 상대 경로를 확인한다 |

먼저 끝나면 동료에게 요청 코드 한 곳을 설명해 본다. 요청을 만드는 줄과 응답을 화면에 반영하는 줄을 구분한다.

## 기말 대비 연습

2일차에 15주 [문제은행](../week15_final_exam/examples/README.md)을 공개한다. 15주 1일차에 같은 문제로 연습하고, 2일차 기말 실기는 은행 문제를 값만 바꿔 낸다. 문제은행의 `w14_rest_edit`는 방명록 글 하나에 PATCH 또는 DELETE 요청 한 개의 `fetch` 코드를 쓴다. 기말 E(REST) 문항은 [15주 안내](../week15_final_exam/README.md)대로 GET·POST·PATCH·DELETE 중 한 요청이다.

1. 13주 [ex03_update/app.js](../week13_guestbook_crud/examples/day2/ex03_update/app.js)의 PATCH 요청(제출 리스너 안 `method: 'PATCH'`)과 [ex04_delete/app.js](../week13_guestbook_crud/examples/day2/ex04_delete/app.js)의 `deleteEntry` 안 DELETE 요청을 읽고, 대상 URL·`method`·`headers`·`body`를 요청마다 적는다.
2. 15주 [w14_rest_edit](../week15_final_exam/examples/w14_rest_edit/README.md)의 공개 연습본에서 `requestPatch(url, message)`의 TODO를 채우고, 같은 글 번호로 다시 조회해 수정 결과를 확인한다. 설정과 공개 키 입력은 그 README를 따른다.
3. 연습에는 자기 태그로 쓴 글만 쓴다. PATCH 200의 빈 배열이나 DELETE 204만으로 성공을 판단하지 않고 같은 번호로 다시 조회한다.
