[실습 페이지](https://github.com/gbox3d/teaching_repo/tree/main/web_programming/weeks/week14_guestbook_project)

# 14주차 · 내 방명록 사이트 과제 지침과 계획안 발표

3~13주에 배운 기능을 모은 사이트(홈·내 정보·방명록)를 2차 과제로 완성하는 방법을 배운다. 출발점은 교재 13주 완성본이고 홈·내 정보는 자기 내용으로 바꾼다. 1일차에는 필수 기능, 시연 장면, 캡처, README 보고서를 정하고 자기 사이트를 점검한다. 2일차에는 계획안을 발표하고 15주 기말 문제은행을 확인한다. 새 기능은 배우지 않는다.

할 일 목록으로 배우는 SPA 기법과 React 소개는 [SPA·Todo·React 특강](../../specials/spa_todo_react/README.md)으로 옮겼다.

## 강의 영상 바로가기

더빙 없이 영어·중국어(간체)·한국어 자막과 배경음악으로 만든 강의 영상이다. 재생 설정(CC)에서 자막 언어를 바꿀 수 있다.

- [14주차 — 내 방명록 사이트 2차 과제 지침과 계획안 발표 (YouTube)](https://youtu.be/IQegjyesQAg)
- [전체 재생목록 — 웹프로그래밍 (Web Programming) 강의 (YouTube)](https://www.youtube.com/playlist?list=PLD6QugJ6h5MU)

## 학습 목표

- 과제의 필수 기능 여섯 가지를 자기 사이트에서 하나씩 확인한다.
- 글 하나를 저장·조회·수정·삭제하는 시연 장면을 버튼과 HTTP 요청으로 적는다.
- 캡처 세 장과 README 2차판에 들어갈 내용을 구분한다.
- 계획안 1쪽으로 되는 기능, 안 되는 기능, 남은 일을 발표한다.

결과물은 1일차의 기능 점검표와 2일차의 계획안 1쪽·3분 발표다. 계획안 발표는 5점, 15주차 최종 제출(저장소·공개 주소·README 2차판·시연 영상)은 15점이다([채점표](rubric.md)). 최종 시연은 제출한 2~3분 시연 영상으로 채점한다.

## 수업 흐름

| 일차 | 설명·시연 30분 | 실습 60분 |
|---|---|---|
| 1일차 | 과제 범위, 필수 기능, 시연 장면, 버튼과 요청, 캡처와 README 보고서 | 필수 기능 점검, 고치기, 계획안 초안 |
| 2일차 | 계획안과 발표 방법, 과제 채점, 제출물, 15주 문제은행 | 계획안 발표와 피드백 |

14주는 두 차시 모두 설명 30분과 실습 60분이다. 8·15주 2차시처럼 일반 차시(60+30)의 예외다.

## 준비

수업 전에 새 저장소 `web-week14`를 만들고 출발 파일을 넣는다. 11~13주에는 학생 저장소가 필수가 아니었으므로 기본 출발점은 교재 13주 [완성 방명록](../week13_guestbook_crud/examples/day2/web-week13/README.md)이다. 그 폴더에서 예제 안내인 `README.md`와 `.git`을 뺀 파일을 복사하고, 홈·내 정보의 소개 글과 그림은 자기 9·10주 저장소(`web-week09`·`web-week10`)의 내용으로 바꾸고, 홈·내 정보와 `app.js`의 `name` 값에 남은 교재 예시 `student01`은 9·10주에 그대로 썼더라도 자기 수업용 별칭과 `<별칭>@example.com`으로 바꾼다. 실명·학번·전화번호·실제 이메일·실제 사진은 넣지 않는다. 9주 README 1차판도 가져온다. 13주까지 자기 사이트를 따로 만들어 왔다면 그것으로 시작해도 된다. 고치다가 교재 13주 완성본의 파일을 다시 가져와 쓰면 그 파일을 계획안의 기능 점검과 README의 '해결한 문제'에 적는다. 이번 주에는 새 예제 파일이 없다.

방명록은 같은 폴더의 `config.json`(Git 제외)에 수업 API 주소·공개 키·방명록 태그를 넣어야 동작한다. 올리기 전에 저장소 최상위에 `.gitignore`를 만들고 [제외 규칙](../../tools/guestbook-api/student-guide.md#1-접속-주소와-설정)의 네 줄(`config.json`, `.env`, `.env.*`, `!.env.example`)을 넣는다. 설정 방법은 13주 [설정과 실행](../week13_guestbook_crud/walkthrough.md#2-rest-client와-브라우저-설정)에 있고, 강의자가 공개 키를 확인하는 곳은 [공개 키 확인](../../tools/guestbook-api/README.md#공개-키-확인)에 있다.

```powershell
node server.mjs
```

`web-week14` 폴더에 [정적 서버](../../tools/static-server/README.md)의 `server.mjs`를 두고 실행한 뒤 `http://localhost:8000/`에서 연다. 방명록 시연과 캡처는 localhost에서 한다. GitHub Pages 주소에는 `config.json`이 없어 방명록에 "같은 폴더의 config.example.json을 config.json으로 복사하고 설정값을 입력하세요."가 보이며, 이것은 감점하지 않는다.

## 이번 주 용어

| 한국어 | English | 中文 |
|---|---|---|
| 과제 계획안 | project plan | 项目计划书 |
| 필수 기능 | required feature | 必备功能 |
| 기능 점검표 | feature checklist | 功能检查表 |
| 사이트 지도 | site map | 网站地图 |
| 최종 제출 | final submission | 最终提交 |
| 알려진 제한 | known limitation | 已知限制 |

## 수업 자료

[강의 슬라이드](https://gbox3d.github.io/teaching_repo/webprg/decks/week14_guestbook_project/index.html) · [한글 원고](slides.md) · [영문 원고](slides_en.md) · [따라하기](walkthrough.md) · [실습지](lab.md)

[과제 안내](project_brief.md) · [채점표](rubric.md) · 15주차 [문제은행](../week15_final_exam/examples/README.md)

## 완료 기준과 다음 수업

- [ ] 1일차: 필수 기능 점검표의 여섯 줄에 됨·안 됨을 적었다.
- [ ] 1일차: 시연 장면마다 누를 버튼과 보내는 요청(POST·GET·PATCH·DELETE)을 적었다.
- [ ] 2일차: 계획안 1쪽에 사이트 소개, 페이지 구성, 점검 결과, 시연 장면, 버튼과 요청, 일정, 실행 환경을 적었다.
- [ ] 2일차: 사이트를 열어 2분 30초 동안 발표했다(1인 3분에 화면 전환 30초 포함).

15주차 1일차에는 문제은행으로 연습하고, 2일차에는 기말 실기를 보고 과제를 최종 제출한다. 문제은행의 `w14_rest_edit`(PATCH·DELETE 중 한 요청)는 13주 2일차에 배운 요청이다. 연습 방법은 [실습지의 기말 대비 연습](lab.md#기말-대비-연습)에 있다.
