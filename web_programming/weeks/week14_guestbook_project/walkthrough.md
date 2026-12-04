[실습 페이지](https://github.com/gbox3d/teaching_repo/tree/main/web_programming/weeks/week14_guestbook_project)

# 14주차 따라하기 · 과제 점검과 계획안

교재 13주 완성본에 자기 홈·내 정보를 넣어 새 저장소 `web-week14`를 만들고, 필수 기능 여섯 가지를 점검해 계획안 1쪽을 만든다. 새 코드는 배우지 않는다. 과제 범위와 배점은 [과제 안내](project_brief.md)와 [채점표](rubric.md)에 있다.

## 1. 수업 전 준비

GitHub에서 새 저장소 `web-week14`를 만들고(Public, README 추가하지 않음) PC에 같은 이름의 폴더를 VS Code로 연다. 교재 13주 [완성 방명록](../week13_guestbook_crud/examples/day2/web-week13/README.md) 폴더의 파일을 복사하되 예제 안내인 `README.md`와 `.git`은 뺀다. 홈(`index.html`)과 내 정보(`about.html`)의 소개 글과 그림은 자기 9·10주 저장소(`web-week09`·`web-week10`)의 내용으로 바꾼다. 두 페이지의 제목·소개 문장·그림 설명(`alt`)·바닥글·아이디·이메일과 `app.js` 첫 줄의 `name` 값(`'student01'`)에 남은 교재 예시는 9·10주에 그대로 썼더라도 자기 수업용 별칭과 `<별칭>@example.com`으로 바꾼다. 실명·학번·전화번호·실제 이메일·실제 사진은 넣지 않는다. 9주에 만든 `README.md`·`screenshots/`·`images/site-map.svg`도 옮긴다. 13주까지 자기 사이트를 따로 만들어 왔다면 그 폴더의 파일을 `.git` 없이 복사해도 된다.

`config.example.json`을 같은 폴더에 `config.json`으로 복사하고 수업 API 주소·공개 키·내 방명록 태그를 넣는다. 저장소 최상위에 `.gitignore` 파일을 만들고 [학생 저장소의 제외 규칙](../../tools/guestbook-api/student-guide.md#1-접속-주소와-설정)의 네 줄(`config.json`, `.env`, `.env.*`, `!.env.example`)을 넣는다. [정적 서버](../../tools/static-server/README.md)의 `server.mjs`도 폴더에 둔다.

현재 폴더: `web-week14`

```powershell
node server.mjs
```

**예상 결과**: `http://localhost:8000/`에서 홈이 열린다. 방명록 제목 아래에 `내 방명록 · student01`처럼 내 방명록 태그가 보인다. Console에 `favicon.ico`의 404 빨간 줄(`Failed to load resource: the server responded with a status of 404 (Not Found)`) 하나가 보일 수 있는데 괜찮다([서버 사용 안내](../../tools/static-server/README.md#터미널에-찍히는-줄-읽기)).

## 2. 1일차 · 필수 기능 점검

[실습지의 점검표](lab.md#1일차--설명-30분-뒤-과제-점검-60분) 순서대로 여섯 기능을 확인하고 됨·안 됨을 적는다.

1. 메뉴로 홈·내 정보·방명록을 오가고, DevTools 기기 툴바(**Ctrl+Shift+M**)로 폭 375px을 본다.
   **예상 결과**: 세 페이지가 열리고 375px에서 메뉴가 세로로 접힌다. 홈·내 정보에 `student01` 같은 교재 문구가 없다.
2. 홈에서 **인사 바꾸기**와 **다크 모드**를 누른다.
   **예상 결과**: 문장과 배경이 바뀌고 클릭 횟수가 오른다.
3. 방명록에서 별칭과 내용을 넣고 **저장**을 누른다. 받은 글 번호를 적는다.
   **예상 결과**: 새 글 번호가 보이고 Network에 POST `201`이 있다.
4. **목록 보기**를 누르고, 새로고침한 뒤 다시 누른다.
   **예상 결과**: 3에서 적은 번호와 내용이 두 번 모두 보인다.
5. **수정할 내용**을 쓰고 그 글 옆 **수정**을 누른다.
   **예상 결과**: 같은 번호에 새 내용이 보이고 `수정 확인 · 글 번호` 뒤에 그 번호가 보인다. Network의 PATCH 응답에는 수정한 행 하나가 있다.
6. 그 글 옆 **삭제**를 누르고 확인창(`글 12번을 삭제하시겠습니까?`처럼 글 번호가 보인다)에서 **확인**을 누른다. 사이트가 같은 번호를 다시 조회한다.
   **예상 결과**: 그 줄만 사라지고 `삭제 확인 · 글 번호` 뒤에 그 번호가 보인다. Network에는 DELETE `204` 다음에 같은 번호의 GET `200`과 응답 `[]`이 있다.

| 기능 | 안 되면 비교할 예제 |
|---|---|
| 세 페이지와 메뉴 | 13주 [완성본 홈](../week13_guestbook_crud/examples/day2/web-week13/index.html) |
| 홈 버튼 | 13주 [완성본 app.js](../week13_guestbook_crud/examples/day2/web-week13/app.js)(`styles.css`를 쓰는 자기 사이트는 6주 [web-week06](../week06_dom_events/examples/day2/web-week06/README.md)) |
| 글 저장 | 13주 [ex01_create](../week13_guestbook_crud/examples/day1/ex01_create/README.md) |
| 목록과 새로고침 | 13주 [ex02_read](../week13_guestbook_crud/examples/day1/ex02_read/README.md) |
| 글 수정 | 13주 [ex03_update](../week13_guestbook_crud/examples/day2/ex03_update/README.md) |
| 글 삭제와 재조회 | 13주 [ex04_delete](../week13_guestbook_crud/examples/day2/ex04_delete/README.md) |

안 되는 기능은 위 표의 예제와 비교해 고친다. 그래도 안 되면 13주 완성본의 해당 파일을 가져와 쓰고 그 사실을 계획안의 기능 점검과 README의 '해결한 문제'에 적는다.

## 3. 1일차 · 시연 장면과 계획안 초안

시연 장면을 버튼과 요청으로 적는다.

| 장면 | 누르는 버튼 | 요청과 확인할 응답 |
|---|---|---|
| 글 남기기 | **저장** | POST `201`, 새 글 번호 |
| 내 글 찾기 | **목록 보기** | GET `200`, 같은 번호와 내용 |
| 내용 고치기 | **수정** | PATCH `200`, 수정한 행 하나 |
| 글 지우기 | **삭제** | DELETE `204`, 같은 번호 GET `200 []` |

[과제 안내의 계획안 1쪽](project_brief.md#계획안-1쪽) 일곱 항목을 채운다. 캡처 세 장은 초안으로 찍어 두고 15주 최종 제출 전에 다시 찍는다. 1절에서 옮긴 9주 `README.md`의 작은 제목을 [과제 안내의 README 틀](project_brief.md#readme-2차판)의 다섯 항목으로 맞추고 지금 아는 내용부터 채운다. 9주 README가 없으면 틀을 그대로 복사한다.

**예상 결과**: 점검표 여섯 줄, 위 대응표, 계획안 초안 1쪽.

1일차 수업 뒤 [5절](#5-1일차-수업-뒤-업로드와-최종-제출-준비)대로 올리고, 2일차 수업 전에 Pages 주소가 열리는지 확인한다.

## 4. 2일차 · 계획안 발표

계획안 1쪽과 실행 중인 사이트를 연다. Pages 주소로 세 페이지와 홈 버튼을, localhost로 글 저장과 목록을 보이며 2분 30초 동안 발표하고, 남은 30초에 다음 발표자에게 화면을 넘긴다. 발표 뒤 받은 의견 한 가지를 계획안에 적는다. 2일차에는 15주 [문제은행](../week15_final_exam/examples/README.md)도 공개한다. 15주 기말 실기 점수는 이 과제와 따로다.

**예상 결과**: 계획안 제출과 발표 기록.

## 5. 1일차 수업 뒤 업로드와 최종 제출 준비

1일차 수업 뒤에 한다. 2일차 발표에서 Pages 주소를 연다. 처음 한 번은 아래 순서로 원격 저장소를 연결하고, 그 뒤에는 `git add .` → `git commit -m "…"` → `git push`만 실행한다.

현재 폴더: `web-week14`

```bash
git init
git add .
git commit -m "14주차 1일차"
git branch -M main
git remote add origin https://github.com/<아이디>/web-week14.git
git push -u origin main
```

**Settings › Pages**에서 main 브랜치를 배포하고 `https://<아이디>.github.io/web-week14/`을 연다.

**예상 결과**: 세 페이지와 홈 버튼이 동작한다. 방명록에는 "같은 폴더의 config.example.json을 config.json으로 복사하고 설정값을 입력하세요."가 보이는데 `config.json`을 올리지 않았기 때문이며 정상이다. GitHub 저장소 파일 목록에 `.gitignore`가 있고 `config.json`과 `.env`가 없는지 확인한다.

15주차 2일차까지 README 2차판(공개 주소, 실행 방법, 기능과 캡처, 코드 설명, 해결한 문제)과 `screenshots/`의 캡처 세 장을 완성해 다시 push한다. 최종 시연은 [과제 안내의 시연 영상](project_brief.md#시연-영상)대로 2~3분 영상을 녹화해 따로 낸다. 영상 파일은 저장소에 올리지 않는다.
