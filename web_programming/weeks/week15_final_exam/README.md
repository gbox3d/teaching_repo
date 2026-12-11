[실습 페이지](https://github.com/gbox3d/teaching_repo/tree/main/web_programming/weeks/week15_final_exam)

# 15주차 — 기말 개인 실기

1~14주 문제은행으로 연습하고 같은 문제를 다른 값으로 푼다. 12~14주의 범위는 서버 방명록 GET·POST·PATCH·DELETE다. 2일차에는 14주 [2차 과제](../week14_guestbook_project/project_brief.md)도 최종 제출한다(저장소·공개 주소·README 2차판·2~3분 시연 영상). 2차 과제는 기말 실기와 따로 [과제 채점표](../week14_guestbook_project/rubric.md)로 평가한다.

## 강의 영상 바로가기

더빙 없이 영어·중국어(간체)·한국어 자막과 배경음악으로 만든 강의 영상이다. 재생 설정(CC)에서 자막 언어를 바꿀 수 있다.

- [15주차 — 기말 개인 실기 · REST 검증 · 오픈북 안내 (YouTube)](https://youtu.be/UbstI6ZmSIc)
- [전체 재생목록 — 웹프로그래밍 (Web Programming) 강의 (YouTube)](https://www.youtube.com/playlist?list=PLD6QugJ6h5MU)

## 학습 목표

1. 요구 화면과 HTTP 요청을 읽고 필요한 코드를 스스로 작성한다.
2. 브라우저 저장과 서버 저장을 구분하고 새로고침 뒤 결과를 확인한다.
3. HTTP 상태뿐 아니라 서버를 다시 읽은 결과로 구현을 확인한다.
4. 공개 주소·저장소·커밋 기록을 제출하고 자신의 코드 한 줄을 설명한다.

## 2일 수업 흐름

| 일차 | 강의·안내 | 학생 활동 |
|---|---|---|
| 1일차 | 60분: 준비 확인 5, 시험 환경 10, 영역·제공 코드 10, 저장·REST 오류 15, 재현 시연 15, 안내 5 | 30분: 폼 저장 10, REST 한 문항 12, 결과·제출 확인 8 |
| 2일차 | 30분: 규칙·API 공간·제출 확인 | 60분: 읽기 3, A~E 구현 40, 재조회·주소 확인 12, 제출 5 |

## 준비

- VS Code·Chrome·Git·Node.js 24와 [정적 서버](../../tools/static-server/README.md)를 준비한다.
- 새 저장소 `web-week15`·Pages·문항 폴더·서버는 수업 전에 준비한다. REST 문항의 `.env`를 만들기 전에 [학생 저장소의 제외 규칙](../../tools/guestbook-api/student-guide.md#1-접속-주소와-설정)을 적용한다. 1일차 업로드는 수업 뒤 진행한다.
- REST 문항은 폴더의 `config.example.js`에 적힌 수업용 HTTPS 서버를 사용한다. `BOOK_ID`에 연습용으로 정한 태그를 넣고, 문항을 처음 열 때 묻는 창에 배부받은 공개 키를 입력한다([공용 설정 안내](../../shared/README.md)). 강의자가 공개 키를 확인하는 위치는 [공개 키 확인](../../tools/guestbook-api/README.md#공개-키-확인)에 있다. 로컬 서버 리허설은 [공용 API 안내](../../tools/guestbook-api/README.md)를 따른다.
- 시험 시작 전에 시험 안내에 적힌 태그와 초기 데이터를 확인한다.
- 시험 PC에서 인터넷 검색과 AI 도구를 열 수 있는지 확인한다.
- 시험은 오픈북이다. 교재·본인 파일·인터넷 검색·AI 도구를 모두 쓸 수 있고, 다른 사람과 대화하거나 화면·파일을 주고받는 것만 금지한다. AI가 만든 코드를 써도 되지만 구술에서는 본인 코드가 하는 일을 자기 말로 설명한다.
- 실제 배점과 제출 경로는 강의자 공지를 따른다.

## 이번 주 용어

| 한국어 | English | 中文 |
|---|---|---|
| 문제은행 | problem bank | 题库 |
| 시작 파일 | starter files | 起始文件 |
| 식별자 | identifier | 标识符 |
| 재조회 | read again | 再次查询 |
| 공개 주소 | public URL | 公开网址 |
| 구술 확인 | oral check | 口头确认 |

## 범위와 평가

| 영역 | 배점(안) | 내용 |
|---|---:|---|
| A 화면 | 3 | HTML·CSS·9주 README |
| B DOM | 3 | 클릭 이벤트·화면 변경 |
| C 폼·목록 | 4 | 입력·목록·삭제 또는 POST 폼 연결 |
| D 브라우저 저장 | 2 | 폼 한 객체의 localStorage 저장·복원·해당 키 삭제 |
| E REST | 3 | GET·POST·PATCH 또는 DELETE 중 한 요청 |
| URL 재현·구술 | 5 | 공개 URL에서 결과 재현 3, 코드 설명 2 |

합계는 20점 안이며 확정은 수업 공지에 따른다. 문항별 구현은 약 8분의 한 기능으로 제한한다. w11은 폼 한 객체, w14는 PATCH 또는 DELETE 하나다. 문항별로 배운 기능 하나를 구현하며 필요한 나머지 코드는 시작 파일로 제공한다. REST 문항은 서버 장애와 구현 오류를 구별한다. 한 문항이 C와 E에 중복 출제되지 않는다.

## 수업 자료

- [문제은행 13문항](examples/README.md) · [실습지](lab.md) · [따라하기](walkthrough.md) · [채점표](rubric.md)
- [슬라이드](slides.md) · [영문 슬라이드](slides_en.md)
- 2차 과제 최종 제출: [14주 과제 안내](../week14_guestbook_project/project_brief.md) · [과제 채점표](../week14_guestbook_project/rubric.md)
- 덱: https://gbox3d.github.io/teaching_repo/webprg/decks/week15_final_exam/index.html

## 완료 기준

- [ ] 1일차에 폼 저장과 REST 한 문항, 두 문항을 연습했다.
- [ ] 2일차에 받은 `exam/` 폴더가 저장소 맨 위에 있고 목차에서 다섯 문제가 열린다.
- [ ] REST 문항은 배부된 자기 시험 공간만 사용하고 요청 후 다시 읽어 확인했다.
- [ ] 공개 주소·저장소 주소·Commits 캡처를 제출했다.
- [ ] 14주 2차 과제의 저장소·공개 주소·README 2차판·시연 영상을 제출했다.
- [ ] 구술에서 코드 한 줄의 역할을 설명했다.
- [ ] 개인정보를 코드·캡처에 넣지 않았다.

## 수업 이후

성적 확인이 끝날 때까지 저장소와 공개 주소를 유지한다. 제출 마감 뒤 코드를 바꾸지 않는다. REST 채점용 서버 데이터의 초기 상태와 변경 기록은 강의자가 별도 보존한다.
