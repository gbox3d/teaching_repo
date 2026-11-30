# 주차별 강의 자료

## 운영 기준

- 15주, 주 2회 × 90분
- 일반 27차시: 강의·시연 60분 + 학생 실습 30분. 필수 수정·강의자 시연·선택 연습을 구분한다.
- 주당 합계는 180분이다. 8·15주 2차시는 안내 30분+실기 60분, 9주 2차시는 안내 5분+발표 75분+피드백 10분이다.
- 1주차는 연습용 폴더 `week01`에서 로컬 Git을, 2주차는 GitHub 저장소 `my-web`과 Pages 등록을 배운다. **Git 설명은 2주차까지다.** 3주차는 `my-web`을 이어 쓰고, **4주차부터는 매주 새 저장소 `web-weekNN`을 만들어 올린다**(아래 실습 루틴).
- 매주 시작점은 지난주 완성본이다(4주차부터 `examples/day2/web-weekNN/`, 그 전은 `examples/day2/`). 자기 코드로 이어 가도 되고, 막히면 교재의 지난주 완성본을 받아 이어 간다. 14주는 예외로 13주 완성본에서 이어 가지 않고 새 할 일 목록을 `day1/ex03_todo_save/`의 시작 틀에서 시작한다.
- 일반 구현 주차는 완료 동작의 캡처 1장을 제출한다. 1주는 웹 화면·Git 기록 2장, 2주는 공개 배포·브랜치 기록 4장이다. 8·9·15주는 평가 주차의 제출 형식을 따른다.
- 실제 실습 배점은 학기별 수업 공지를 따른다. 제공 코드의 동작을 시연한 것과 학생이 직접 구현한 범위를 구분한다.
- 고정 평가 주: 8주 중간 개인 실기, 9주 1차 과제 발표, 15주 기말 개인 실기. 14주는 할 일 목록으로 SPA 기법과 React를 배우는 구현 실습이며 레포트는 별도 과제다. 두 실기는 그때까지의 실습 제출로 만든 문제 은행에서 낸다(8주 1~7주, 15주 1~14주 누적).
- 기본 문제를 먼저 완성하고 남는 시간에 확장 문제를 수행한다.

시험과 발표 주차는 대학 일정과 분반 인원에 따라 실제 평가 시간이 달라질 수 있다. 공개 자료에는 평가 구조와 연습 절차만 두며, 학기별 실제 문항·정답·학생 정보는 별도 비공개 공간에서 관리한다.

## 실습 루틴 (3주차부터)

3주부터 파일과 실행 환경, 새 주차 저장소를 수업 전에 준비한다. 강의 첫 5분에 실행 상태를 확인하고 학생 실습 30분에는 그 주의 필수 수정·동작 확인·캡처를 한다. 저장소 업로드는 수업 뒤 정리다. 처음 배우는 문법을 시간 부족을 이유로 과제로 넘기지 않는다.

Git 은 **2주차까지만 설명한다**(GitHub Pages 등록까지). 3주차부터는 Git 설명 없이 웹에 집중하고, 아래 올리기 순서만 따른다. 명령의 뜻은 2주차에 배웠다.
**매주 새 저장소를 만든다.** 이름은 `web-week04`, `web-week05` … 이고, 공개 주소는 `https://<아이디>.github.io/web-week05/`이다(3주차까지는 `my-web`).

```text
web-week05/
  index.html  about.html  guestbook.html  styles.css  app.js  images/   ← 이번 주 만들기. 지난주 완성본에서 시작
  ex/                                                                  ← 비교 파일(값을 바꿔 보는 실험)
  server.mjs                                                           ← 정적 서버(5주차부터)
```

**수업 전 준비** — 새 폴더 `web-weekNN`을 VS Code로 연다. 전 주 완성본과 오늘의 예제 폴더를 배부 자료에서 복사한다. 교재를 직접 받을 때는 저장소 **Code › Download ZIP**으로 받아 필요한 폴더를 복사한다. 예제별 HTML·JS·README와 공용 자산의 상대 경로를 유지한다. 파일 하나씩 Raw로 받는 작업을 30분 실습에 넣지 않는다.

**저장소 준비와 수업 뒤 업로드** — GitHub에서 새 저장소 `web-weekNN`을 만든다(Public, README 추가하지 않음). 저장소 준비 때 처음 한 번 연결하고 수업 뒤에는 수정한 파일을 commit·push한다. 예를 들어 5주차 첫 업로드는 다음과 같다.

```bash
git init
git add .
git commit -m "5주차 1일차"
git branch -M main
git remote add origin https://github.com/<아이디>/web-week05.git
git push -u origin main
```

저장소 **Settings › Pages › Branch: main, /(root) › Save**를 설정하고 배포 완료 후 공개 주소를 연다. 설정은 매주 새 저장소 준비 때 한 번 한다.

**2일차 준비** — 같은 PC의 폴더를 이어 쓴다. 없으면 수업 전에 `git clone https://github.com/<아이디>/web-weekNN.git` 뒤 **File › Open Folder**로 연다.

**수업 뒤 정리** — `git add .` → `git commit -m "…"` → `git push` → 공개 주소에서 동작 확인. 수업 중 캡처와 공개 동작이 같은지 대조한다.

**공용 PC**는 매 실습 끝에 **자격 증명 관리자 › Windows 자격 증명**에서 `git:https://github.com`을 제거한다.

**Pages 반영 지연 규칙** — 각 주 `lab.md` "막혔을 때" 표의 첫 줄에 둔다.

- 공개 페이지는 배포가 끝난 뒤 반영된다. 수업 뒤 확인 중 지연되면 로컬 화면과 GitHub **Commits** 탭을 남기고 다음 수업 준비 시간에 Pages를 확인한다.
- 11주차는 localhost에서 저장·복원 결과를 캡처한다. 같은 브라우저·origin에서 새로고침 후 복원되는지 확인한다. 이후 공개 주소로 배포하면 origin이 달라 로컬 데이터는 자동으로 옮겨지지 않는다. 12주차 이후의 제출 주소는 해당 주차 안내를 따른다.
- push 가 거부되거나 로그인 창이 안 뜨면 [2주차 막혔을 때 표](week02_github_pages/lab.md)를 본다.

**정적 서버** — [`../tools/static-server/`](../tools/static-server/README.md)의 `server.mjs` 한 파일을 그 주 폴더에 두고 `node server.mjs` → `http://localhost:8000/`. 5주차 2일차에 처음 설명한다. 저장·fetch 실습 전에는 Node.js 24 이상 또는 조교가 준비한 대체 정적 서버에서 같은 origin으로 실행되는지 확인한다.

## 주차 폴더 구성

각 폴더는 같은 구조를 사용한다.

| 파일·폴더 | 역할 |
|---|---|
| `README.md` | 첫 줄에 실습 페이지 링크. 이번 주 질문 · 학습 목표 · 결과물(캡처 예) / 2일 수업 흐름 · 준비 / **이번 주 용어**(한국어 · English · 中文) · 이번 주 범위 / 수업 자료(덱 주소) / 완료 기준(캡처 1장) · 다음 수업 연결 · 공식 참고 자료 |
| `slides.md` | Marp 원고. `---`가 슬라이드 구분자. 일반 차시 강의·시연 60분의 구간과 합계를 적는다. 평가 차시 예외는 별도로 표시한다. 태그·명령·속성·GitHub 화면 이름은 영문 원어를 쓴다 |
| `walkthrough.md` | 처음부터 그대로 따라 하는 단계(할 일 → 예상 결과). 명령 앞에 "현재 폴더"를 적는다. 만들기 파일(`day2/web-weekNN/`, 3주차까지는 `dayN/`)의 전체 코드 블록은 예제 파일과 글자 단위로 같다 |
| `lab.md` | 실습 페이지 링크, 일반 차시 0–30분 시간표, 학생 수정 구역·힌트, 오류 해결, 제출물. 사전 준비·실습·수업 뒤 업로드를 구분하고 평가 차시는 별도 시간표를 쓴다 |
| `examples/README.md` | 비교 파일 표(열면 보이는 것 · 보여 주는 원리 · 바꿔 볼 값)와 조립표(만들기 파일의 줄이 어느 비교 파일에서 왔나) |
| `examples/day1/` · `examples/day2/` | 그날 쓰는 예제. `examples/` 바로 아래에는 `README.md`와 이 두 폴더만 둔다(8·15주는 문제 은행 — 아래 시험·과제 주차) |

`examples/dayN/`의 규칙은 다음과 같다.

- 예제는 개념별 폴더의 `index.html`과 `app.js`로 구성한다. 14주 React 예제는 예외로 `index.html` 하나에 JSX를 인라인 `<script type="text/babel">`로 둔다. 번호는 한 주 안에서 이어 센다. 새 예제의 스타일은 공용 CSS로 분리하며 배포 시 공용 자산과 상대 경로를 유지한다.
- 만들기는 마지막 하나, `day2/web-weekNN/`뿐이다. 폴더 이름이 그 주 저장소 이름과 같다. 2일차 끝의 `web-weekNN` 저장소 맨 위 전체이고 다음 주의 시작점이다. 13주 완성본은 예외로 14주의 시작점이 아니다(14주는 새 할 일 목록을 만든다).
- 3주차까지는 `dayN/`이 그날 수업이 끝났을 때의 **`my-web` 전체 파일**이다(그 주에 바뀌지 않은 파일도 포함).
- 만들기 파일은 학생 수정 구역과 제공 구역을 나눈다. JavaScript는 클래식 `<script src="app.js" defer>`와 브라우저 기본 API를 사용한다. 14주 React 예제만 React·ReactDOM 18.3.1과 Babel 7.29.13을 cdnjs CDN에서 읽는다. 페이지 동작은 JS 하나로 조립하고 설정 등 제공 기능을 따로 연결할 때는 로딩 순서를 설명한다. W3.CSS를 쓰는 예제는 cdnjs CDN과 W3.CSS 기본 클래스로 작성한다. 추가 CSS는 이교수님이 해당 실습에 직접 지시한 경우에만 쓴다.
- 모든 `dayN/index.html`(4주차부터는 `day2/web-weekNN/index.html`)은 브라우저 Console 오류 0으로 열린다. 비교 파일의 오류는 주석을 풀거나 버튼을 눌러 일부러 낼 때만 난다.

시험·과제 주차는 같은 파일 세트에 다음을 더한다. 8·9·15주도 `README.md`·`slides.md`·`walkthrough.md`·`lab.md`를 두며, `lab.md`에는 1일차 연습·준비와 2일차 평가 시간표를 둔다. 14주는 다른 구현 주차처럼 2일간 실습한다.
8·15주 `examples/`에는 날짜 폴더 대신 은행 목록 `README.md`와 문제 폴더 `wNN_*`를 둔다. 문제 하나는 한 주의 실습 제출이고, 시험은 같은 문제를 값만 바꿔 낸다. 해답은 공개하지 않는다.

| 주차 | 추가 파일 |
|---:|---|
| 8 | `exam_structure.md`, `rubric.md`, `examples/README.md`(1~7주 문제 은행 목록), `examples/w01_*`~`w07_*`(문제 폴더) |
| 9 | `project_brief.md`, `rubric.md` |
| 14 | 할 일 목록 구현 자료(SPA 기법·React 소개). 기존 레포트 문서 경로(`project_brief.md`·`rubric.md`·`demo_outline.md`)에는 별도 과제 안내를 둔다 |
| 15 | `rubric.md`, `examples/README.md`(1~14주 누적 문제 은행 목록), `examples/w09_*`~`w14_*`(문제 폴더. 1~7주 문제는 8주 폴더의 것을 함께 쓴다) |

PT 원고는 내용 변경 이력을 추적하기 위해 Markdown으로 관리한다. 필요할 때 Marp CLI 또는 VS Code Marp 확장으로 HTML, PDF, PPTX로 내보낼 수 있다.

## 주차 목록

| 주차 | 주제 | 이번 주 결과물 | 폴더 |
|---:|---|---|---|
| 1 | 웹 실행 구조와 Git 상태 | 연습 폴더 `week01`의 `index.html` 화면과 `git log --oneline` 3줄 | [`week01_web_git`](week01_web_git/) |
| 2 | GitHub와 공개 배포 | `my-web` push · Pages 공개 URL · `about` 브랜치와 merge (캡처 4장) | [`week02_github_pages`](week02_github_pages/) |
| 3 | 시맨틱 HTML과 form | 공개 URL의 `guestbook.html` 폼과 세 페이지 nav | [`week03_semantic_html`](week03_semantic_html/) |
| 4 | CSS와 반응형 UI | 기기 모드 375px에서 nav가 세로로 접히는 꾸민 `index.html` | [`week04_responsive_css`](week04_responsive_css/) |
| 5 | JavaScript 데이터와 함수 | 함수가 만든 인사말이 페이지에 보이고 Console에 값이 찍힌 화면 | [`week05_javascript_data`](week05_javascript_data/) |
| 6 | DOM과 클릭 이벤트 | [다크 모드]로 배경이 바뀌고 "클릭 N회"가 표시된 `index.html` | [`week06_dom_events`](week06_dom_events/) |
| 7 | CSS 응용 | 반응형 메뉴와 타임라인을 구성하고, 방명록에서 작성자·시각·본문을 최신 글부터 확인한다 | [`week07_form_input`](week07_form_input/) |
| 8 | 중간 개인 실기 | 1일차 [1~7주 문제 은행](week08_midterm/examples/README.md) 연습, 2일차 중간 실기 — `web-week08/exam/` 공개 주소 · 저장소 주소 · Commits 탭 캡처 | [`week08_midterm`](week08_midterm/) |
| 9 | 마크다운과 1차 과제 발표 | 표·그림·소스 코드·SVG 도표가 들어간 저장소 `README.md` 1차판과 2분 시연(방명록 목록에 두 줄 남기기 포함) | [`week09_readme_presentation`](week09_readme_presentation/) |
| 10 | 배열 데이터를 목록으로 그리기 | 글을 배열에 모아 목록을 다시 그려, 3개를 쌓고 1개를 지운 뒤 "2개"가 표시된 방명록 | [`week10_array_list`](week10_array_list/) |
| 11 | 객체와 localStorage | 강의 60분·실습 30분, ex06 폼의 새로고침 후 복원과 저장 JSON | [`week11_object_localstorage`](week11_object_localstorage/) |
| 12 | Promise와 async/await로 배우는 fetch | 타이머와 GET 요청을 `.then()`과 `await` 두 방식으로 기다리고 선택한 나라의 공휴일 목록 표시 | [`week12_fetch_json`](week12_fetch_json/) |
| 13 | REST 방명록 CRUD | 글 하나를 생성·조회·수정·삭제하고 같은 번호로 결과 확인 | [`week13_guestbook_crud`](week13_guestbook_crud/) |
| 14 | Todo 앱으로 배우는 SPA 기법과 React 소개 | 추가·완료·삭제가 새로고침 뒤에도 남는 할 일 목록에서 `#done` 화면 캡처, 같은 목록의 React판 | [`week14_spa_todo`](week14_spa_todo/) |
| 15 | 기말 개인 실기 | 1일차 [1~14주 누적 문제 은행](week15_final_exam/examples/README.md) 연습, 2일차 기말 실기 — `web-week15/exam/` 공개 주소 · 저장소 주소 · Commits 탭 캡처 | [`week15_final_exam`](week15_final_exam/) |

폴더 이름은 그 주의 주제를 따른다. 2026-10-25에 6·7·9·10·11·12주 폴더 이름을 실제 주제에 맞게 바꿨다. 옛 이름의 슬라이드 주소(`.../webprg/decks/<옛 폴더명>/`)는 새 덱으로 넘어간다.

2026-11-13에 12~14주를 공용 REST 방명록으로 개편했다. 기존 링크를 유지하려고 이 세 주의 폴더 이름은 보존한다. 2026-11-30에 14주를 다시 서버 없는 할 일 목록(SPA 기법·React 소개)으로 바꾸고 폴더를 `week14_project_presentation`에서 `week14_spa_todo`로 옮겼다. 옛 슬라이드 주소는 새 덱으로 넘어간다.
2026-11-18에 7주차를 W3.CSS 소개와 방명록 변환으로 개편했다. 기존 링크를 유지하려고 `week07_form_input` 폴더 이름은 보존한다.
강의자 서버 준비는 [`tools/guestbook-api`](../tools/guestbook-api/README.md)를 따른다.
기본 예제 URL은 로컬 리허설용이다. 공개 페이지·다른 기기의 공유 확인은 검증한 공용 HTTPS API를 연결한 뒤 수행한다.

## 자료 작성 원칙

- **학생 기준선**: 프로그래밍 경험이 거의 없는 대학생이다. 1주차에 URL·요청과 응답·HTML/CSS/JS의 역할·DevTools와 로컬 `git init → add → commit`, 2주차에 GitHub 저장소 `my-web`·push·Pages·브랜치와 merge까지 배웠다. 그 밖의 것은 모른다고 전제한다.
- **기준 자료 우선순위**: (1) 강의자 판서와 Git·GitHub 슬라이드 → (2) 수업계획서의 평가 배점 → (3) MDN 입문 순서(HTML → CSS → JavaScript → DOM → 폼 → 저장 → fetch). 순서·용어·API는 이 셋과 같게 쓴다.
- 새 문법·API와 제공 코드를 구분하고 학생이 직접 바꿀 줄을 명시한다. 제공 코드를 읽고 결과를 확인하는 시간도 실습 시간에 포함한다. 3주 이후 add·commit·push는 이미 배운 순서로 수업 뒤에 정리한다.
- 일반 주차는 완료 동작 캡처를 남긴다. 1주 2장·2주 4장과 평가 주차는 예외이며 각 주 제출 안내와 일치시킨다.
- `slides.md`에는 해당 주차의 강의 시간에 맞는 개념과 시연 코드를 둔다. 긴 설명은 강의 대본(비공개)으로 분리한다.
- 예제는 한 번에 한 개념만 보여 주는 최소 코드로 만든다.
- `lab.md`에는 정답 전체 대신 완료 조건과 단계별 힌트를 둔다. "막혔을 때" 항목은 실제로 재현해 본 Console·터미널 문구를 그대로 적는다.
- **표준 API·표준 용어만 쓴다**: `document.querySelector`, `textContent`, `addEventListener`, `classList`, `createElement`/`append`, `localStorage`, `JSON`, `fetch`/`await`. 클릭·제출 리스너 안에서 화면을 직접 바꾼다. 목록을 다시 그리는 함수 이름은 `showList()`로 통일한다. 14주 React 예제는 예외로 CDN의 React·ReactDOM과 `React.useState`를 쓰고, 다시 그리기는 `showList()` 대신 React가 맡는다.
- **학기 범위 밖**: 번들러, npm 패키지, 서버 DB 구축·로그인 구현, 화살표 함수, `map`·`filter`·`forEach`, 클래스, 구조 분해, spread, `git rebase`. 12주는 공개 API의 GET과 Promise, 13주는 강의자가 운영하는 방명록 API 호출을 다룬다. 14주 React 예제도 학기 문법으로 쓰고, React 문서의 관용 문법(구조 분해·`map`·화살표 함수)은 2차시 대조 장에서 읽기만 한다.
- 표준 입문 교재에 없는 설계 틀과 용어는 들여오지 않는다. 금지 목록은 강의자 설계 문서가 관리하며, 주차 검사 스크립트가 공개·비공개 문서를 모두 검사한다.
- 문법·API는 처음 필요한 주에 도입한다. 배열·반복처럼 중심 학습 내용은 해당 차시 강의·실습 시간을 확보하고, 제공 보조 코드는 직접 구현 평가에서 제외한다.

| 문법·API | 처음 쓰는 주 | 형태 |
|---|---|---|
| `<script src="app.js" defer>`, `console.log`, Console 오류 줄(파일:줄) 읽기 | 5주 1일차 | 정식 항목 |
| `let`·`const`, 숫자·문자열, 템플릿 문자열 `` `${}` `` | 5주 1일차 | 정식 항목 |
| `if / else`, 비교 `===`·`>=`, `function` 정의·호출·`return` | 5주 2일차 | 정식 항목 |
| `document.querySelector('#greeting').textContent = …` | 5주 2일차 | 정식 항목(ex09) |
| `addEventListener('click', function () { })` | 6주 1일차 | 정식 항목 |
| `classList.add / remove / toggle` | 6주 2일차 | 정식 항목 |
| W3.CSS CDN·입력·버튼·카드·메뉴 클래스 | 7주 | 정식 항목 |
| `addEventListener('submit', function (event) { })`, `event.preventDefault()`, `input.value`, `trim()` | 7주 2일차 | 제공 폼 코드의 동작 확인 |
| `focus()`, `form.reset()`, `if` 안의 `return` | 7주 2일차 | 제공 폼 코드의 입력 확인·초기화 |
| `addEventListener('input', …)`, 미리 만든 함수 이름만 맡기기 | 7주 2일차 | 제공 폼 코드 참고. 직접 구현 평가는 하지 않는다 |
| `createPost`·`prepend`·`Intl.DateTimeFormat` | 7주 2일차 | 최신순 피드와 작성 시각을 표시하는 제공 코드 |
| 배열 `[ ]`·`push`·`length`·`[i]`·고전 `for` | 10주 1일차 | 등록순 문자열 목록에서 배열 인덱스와 화면의 줄을 비교 |
| `createElement`·`textContent`·`append`, `innerHTML = ''`(비우기 전용) | 10주 1·2일차 | 정식 항목 |
| `splice(i, 1)` | 10주 2일차 | 복붙 틀(삭제 버튼 틀 안) |
| 객체 `{ name: …, message: …, date: … }`, 점 표기 | 11주 1일차 | 필드·배열 인덱스 직접 수정 |
| `JSON.stringify` / `JSON.parse`, `localStorage.setItem / getItem / removeItem` | 11주 2일차 | 정식 항목 |
| `||`(if 안의 "또는", 값 자리의 `JSON.parse(…) || []`) | 11주 방명록 완성본 | 강의자 시연 참고. ex06 폼 예제는 `null`을 명시적으로 검사한다 |
| Promise 상태·`.then()`·`.catch()`, `async function`·`await` | 12주 1일차 | 타이머 Promise를 `.then()`과 `await`로 기다리는 비교, `async` 함수 안의 `return`(성공 값)·`throw`(실패 이유), 같은 GET에서 응답과 JSON 본문을 순서대로 기다리는 두 방법 |
| `response.ok`, `try / catch / finally` | 12주 1·2일차 | HTTP 오류와 통신 실패 비교, 실패 후 다시 조회 |
| POST, `headers`, `body`, `JSON.stringify` 요청 본문 | 13주 1일차 | 정식 항목 |
| PATCH·DELETE, `book_id`와 서버 `id`, 204의 빈 본문 | 13주 2일차 | 글을 수정하고 목록에서 해당 글의 삭제 버튼을 누른 뒤 같은 번호로 재조회 |
| `Date.now()`, `<input type="checkbox">`·`checked`, `change` 이벤트 | 14주 1일차 | 할 일 객체의 `id`와 완료 표시. 위치는 제공 함수 `findTodoIndex(id)`(`for`·`if`·`return`)로 얻고 10주의 `splice(i, 1)`로 지운다 |
| `location.hash`, `window.addEventListener('hashchange', …)` | 14주 2일차 | 버튼으로 hash를 바꿔 전체·할 일·완료 화면을 고른다. 정적 `href="#…"` 대신 `<button type="button">`을 쓴다 |
| React·ReactDOM CDN, JSX와 `{값}`, 컴포넌트 함수와 props, `React.useState`, `key`, 입력 칸·체크 상자의 `event.target` | 14주 2일차 | 소개 25분. 학생은 남은 개수만 더한다. 정규 시험에 내지 않는다 |

- **개인정보**: 예시 아이디는 `student01`, 이메일은 `student01@example.com`, 저장소는 3주차까지 `my-web`, 4주차부터 `web-week04`·`web-week05`…, 공개 주소는 `https://student01.github.io/web-week05/`이다. 공개 저장소·캡처·예제에 실명·학번·전화번호·실제 이메일을 넣지 않는다.
- 시험 주(8·15주) 폴더에는 문제 은행(문제 문장·시작 파일)과 채점표만 두고, 시험에 내는 값과 해답은 별도 비공개 공간에서 관리한다.

## README "이번 주 용어" 표

모든 주차 README의 "이번 주 용어" 절에 한국어 · English · 中文 3열 표를 5~8행 둔다. 그 주에 처음 나오는 말만 넣고, 다음 주부터는 새로 나온 말로 갈아 끼운다. 본문에서도 태그·명령·속성·GitHub 화면 이름은 영문 원어를 그대로 쓴다.

```markdown
## 이번 주 용어

| 한국어 | English | 中文 |
|---|---|---|
| 요소 | element | 元素 |
| 속성 | attribute | 属性 |
| 선택자 | selector | 选择器 |
| 이벤트 | event | 事件 |
| 저장소 | repository | 仓库 |
| 올리기 | push | 推送 |
```

실제 예는 [2주차 README](week02_github_pages/README.md#이번-주-용어)에 있다.

## 실습 페이지 링크 규칙

- `README.md` 첫 줄, `lab.md` 본문, `slides.md`의 실습 인계 슬라이드에 절대 주소를 넣는다.
  `https://github.com/gbox3d/teaching_repo/tree/main/web_programming/weeks/<폴더명>`
- `README.md`에는 덱 주소도 적는다.
  `https://gbox3d.github.io/teaching_repo/webprg/decks/<폴더명>/index.html`
- `slides.md`에서 `lab.md`·`walkthrough.md`로 가는 링크는 상대 링크로 쓴다. 사이트 빌드가 GitHub blob 주소로 바꿔 준다.

## 공식 참고 자료

- [MDN 웹 개발 학습하기](https://developer.mozilla.org/ko/docs/Learn_web_development)
- [MDN HTML](https://developer.mozilla.org/ko/docs/Web/HTML) · [MDN CSS](https://developer.mozilla.org/ko/docs/Web/CSS) · [MDN JavaScript](https://developer.mozilla.org/ko/docs/Web/JavaScript)
- [GitHub Pages 문서](https://docs.github.com/ko/pages)
- [Git 공식 문서](https://git-scm.com/doc)
