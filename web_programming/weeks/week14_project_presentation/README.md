[실습 페이지](https://github.com/gbox3d/teaching_repo/tree/main/web_programming/weeks/week14_project_presentation)

# 14주차 · Todo 앱으로 배우는 SPA 기법과 React 소개

13주까지의 방명록은 메뉴를 누를 때마다 HTML 페이지를 새로 받았다. 이번 주에는 서버 없이 할 일 목록(Todo) 한 페이지를 만들며 페이지를 다시 받지 않고 화면을 바꾸는 방법을 배운다. 1차시는 배열 상태를 바꾸고 `showList()`로 다시 그린 뒤 localStorage에 저장한다. 2차시는 주소의 `#` 뒤 값으로 전체·할 일·완료 화면을 고르고, 같은 목록을 React로 만들어 비교한다. 각 차시는 강의·시연 60분과 학생 실습 30분이다.

## 학습 목표와 결과물

1. 할 일 한 개를 `id`·`text`·`done` 속성을 가진 객체로, 목록을 그 배열로 두고 배열을 바꿀 때마다 `showList()`로 다시 그린다.
2. 완료와 삭제는 화면의 줄 번호가 아니라 `id`로 찾는다. 바꿀 때마다 `saveList()`로 저장한다.
3. `location.hash`와 `hashchange`로 한 페이지 안에서 보기를 바꾸고, 직접 입력한 주소·새로고침·뒤로 가기에서도 같은 화면을 연다.
4. React 컴포넌트와 `React.useState`로 같은 목록을 그리고, `showList()`를 부르는 방식과 비교한다.

결과물은 `web-week14`의 `#done` 화면 캡처 1장이다. 할 일 세 개 중 하나를 완료 처리하고 **완료** 메뉴를 누른 화면에 완료한 한 줄, '남은 할 일 2개', 주소창의 `#done`이 보이게 찍는다.

## 두 차시 수업

| 차시 | 강의·시연 60분 | 학생 실습 30분 |
|---|---|---|
| 1차시 | 준비 5, 페이지 이동과 다시 그리기 10, 할 일 객체와 `showList()` 15, 완료·삭제와 `id` 15, 저장과 복원 10, 실습 안내 5 | 빈칸 1 10분, 빈칸 2 7분, 빈칸 3 7분, 새로고침 확인 6분 |
| 2차시 | 준비 5, `location.hash`와 `hashchange` 10, 필터 화면과 남은 개수 15, React 첫 화면 10, 같은 목록을 React로 10, React 문서와 대조 5, 실습 안내 5 | 빈칸 4 8분, 빈칸 5 7분, 확인과 캡처 7분, React 빈칸 6 8분 |

시연 예제와 시간은 [예제 색인](examples/README.md)에 있다. 강의 시간의 예제는 강의자가 조작하며, 학생은 30분 실습에서 아래 빈칸만 쓴다.

## 학생이 쓰는 빈칸

`day1/`·`day2/`로 시작하는 경로는 14주 `examples/` 아래 기준이고, `web-week14`는 학생이 만드는 저장소다.

- 1차시: 새 저장소 `web-week14`에 `day1/ex03_todo_save/`의 `index.html`과 `app.start.js`를 복사하고 `app.start.js`를 `app.js`로 바꿔 시작한다.
- 2차시: `day2/web-week14/`의 `index.html`과 `app.start.js`(1차시 빈칸까지 채운 상태)로 바꿔 시작한다. `app.start.js`는 이름을 `app.js`로 바꿔 1차시 `app.js`를 덮어쓴다. 1차시를 못 끝낸 학생도 같은 시작점에서 2차시를 한다. 저장 키가 달라(`week14-ex03-todos` → `week14-todos`) 1차시에 넣은 할 일은 보이지 않는다.
- 빈칸 6: `day2/ex07_react_todo/index.start.html`을 `web-week14` 안의 `react/index.html`로 복사해 연다. CDN만 읽으므로 다른 파일이 필요 없다.

| 번호 | 파일 | 자리와 줄 수 | 차시·실습 시간 | 기대 결과 |
|---|---|---|---|---|
| 1 | `day1/ex03_todo_save/app.start.js` | `showList()`의 `for` 안 끝, 4줄(`label`에 체크 상자와 글자 붙이기 2줄, 완료면 `li`에 `w3-opacity`, `list.append(li)`) | 1차시 0–10분 | 추가한 할 일이 목록 끝에 보인다 |
| 2 | 같은 파일 | 체크 상자 `change` 리스너 안, 3줄(`todos[index].done = checkbox.checked;`, `saveList();`, `showList();`). 첫 줄 `const index = findTodoIndex(todo.id);`는 제공 | 1차시 10–17분 | 완료하면 흐려지고 새로고침 뒤에도 흐리다 |
| 3 | 같은 파일 | 삭제 버튼 리스너 안, 4줄(`findTodoIndex` 결과로 `splice`, `saveList()`, `showList()`) | 1차시 17–24분 | 누른 줄만 사라지고 새로고침 뒤에도 없다 |
| 확인 | 같은 파일 | 확인 전에 시험 삼아 넣은 할 일을 지운다. 할 일 세 개 추가 → 하나 완료 → 완료하지 않은 다른 하나 삭제 → 새로고침 | 1차시 24–30분 | 남은 두 줄 중 완료한 한 줄이 흐리다 |
| 4 | `day2/web-week14/app.start.js` | `isVisible(todo, filter)` 안 `if` 두 줄. 마지막 `return true;`는 제공 | 2차시 0–8분 | 시작 상태에서는 모든 화면에 전부 보이고, 채우면 `#active`에서 흐리지 않은 줄만, `#done`에서 흐린 줄만 보인다 |
| 5 | 같은 파일 | 남은 개수, 5줄(`let left = 0;`, `for`·`if`로 세기 3줄, `count.textContent`) | 2차시 8–15분 | 어느 화면에서도 '남은 할 일 N개'가 완료 안 한 수와 같다 |
| 확인·캡처 | `web-week14` | 확인 전에 시험 삼아 넣은 할 일을 지운다. 할 일 세 개 추가 → 하나 완료 → 주소창에 직접 `#done` 입력, 뒤로 가기, 새로고침, 없는 주소 `#abc` | 2차시 15–22분 | 캡처 1장: 할 일 세 개 중 하나를 완료한 뒤의 `#done` 화면(완료한 한 줄과 '남은 할 일 2개', 주소창이 보이게). localhost 화면도 인정한다. Pages 업로드는 수업 뒤에 한다 |
| 6 | `web-week14/react/index.html`(`day2/ex07_react_todo/index.start.html`의 사본) | `TodoApp` 안 남은 개수 세기 4줄, JSX `<p>` 1줄 | 2차시 22–30분 | React 화면에도 '남은 할 일 N개'가 보이고 완료할 때마다 바뀐다 |

빈칸 6은 필수다. 빈칸 1~5의 완성 코드는 각 폴더의 `app.js`, 빈칸 6은 `day2/ex07_react_todo/index.html`에 있다. 캡처는 빈칸 6 앞의 15–22분에 먼저 끝낸다. React에서 막혀도 제출할 캡처는 남는다. 시간이 모자라면 강의자가 1차시는 빈칸 3, 2차시는 빈칸 6을 완성 코드로 나눠 준다.

## 준비

수업 전에 GitHub에 새 저장소 `web-week14`를 만들고 PC에 같은 이름의 폴더를 연다. 14주는 13주 완성본에서 이어 가지 않는다. 방명록 API·설정 파일·공개 키는 쓰지 않는다.

`teaching_repo` 폴더에서 실행해 예제를 연다. 학생 폴더에서는 `server.mjs`를 폴더에 두고 `node server.mjs`로 연다([정적 서버 안내](../../tools/static-server/README.md)).

```powershell
node web_programming/tools/static-server/server.mjs web_programming 8111
```

- 1차시: [ex01 열기](http://localhost:8111/weeks/week14_project_presentation/examples/day1/ex01_todo_list/)
- 2차시: [ex04 열기](http://localhost:8111/weeks/week14_project_presentation/examples/day2/ex04_hash/)

화면은 [W3.CSS 4.1.0](https://cdnjs.cloudflare.com/ajax/libs/w3-css/4.1.0/w3.min.css)을 CDN에서 읽는다. React 예제는 React·ReactDOM 18.3.1과 Babel 7.29.13을 CDN에서 더 읽는다(주소는 [예제 색인](examples/README.md#외부-파일)). 정규 주차에서 CDN으로 JavaScript 라이브러리를 읽는 곳은 이 React 예제뿐이다. 설치와 빌드는 하지 않는다.

React 예제의 Console에는 정상일 때도 다음 두 줄이 보인다. 오류가 아니다.

- `Download the React DevTools for a better development experience: https://reactjs.org/link/react-devtools`
- `You are using the in-browser Babel transformer. Be sure to precompile your scripts for production - https://babeljs.io/docs/setup/`

처음 열 때 `favicon.ico`의 404 빨간 줄(`Failed to load resource: the server responded with a status of 404 (Not Found)`) 하나가 보일 수 있는데 이것도 괜찮다([서버 사용 안내](../../tools/static-server/README.md#터미널에-찍히는-줄-읽기)). 바닐라 JS 예제에서도 같다.

## React에서 다른 점

React 예제도 학기 문법으로 쓴다. 상태는 `const todosState = React.useState([]);`에서 `todos = todosState[0]`, `setTodos = todosState[1]`로 꺼낸다. 목록은 `for`로 JSX를 배열에 `push`해 만들고 줄마다 `key={todos[i].id}`를 붙인다.

바닐라 JS에서는 배열을 바꾼 뒤 `showList()`를 직접 불렀다. React에서는 새 배열을 만들어 `setTodos`에 넘기면 React가 다시 그린다. 같은 배열을 `splice`로 지우거나 `todos[i].done`을 직접 바꾼 뒤 그 배열을 넘기면 React는 바뀐 것이 없다고 보고 다시 그리지 않는다. Console 오류도 나지 않는다. 추가에서는 입력 칸을 비우는 `setText('')`가 따로 다시 그려 같은 실수가 가려진다.

React 문서와 검색 결과는 구조 분해·`map`·화살표 함수로 쓴다. 그 모양은 2차시 50–55분 대조 장에서만 본다. 학기 범위 밖 문법이라 실습과 시험에는 쓰지 않는다.

## 이번 주 용어

| 한국어 | English | 中文 |
|---|---|---|
| 상태 | state | 状态 |
| 다시 그리기 | re-render | 重新渲染 |
| 한 페이지 앱(SPA) | single-page application | 单页应用 |
| 해시(주소의 # 뒤) | hash (URL fragment) | 哈希(网址片段) |
| 필터 | filter | 筛选 |
| 컴포넌트 | component | 组件 |
| 속성 값(props) | props | 属性(props) |

## 수업 자료

[강의 슬라이드](https://gbox3d.github.io/teaching_repo/webprg/decks/week14_project_presentation/index.html) · [한글 원고](slides.md) · [영문 원고](slides_en.md) · [따라하기](walkthrough.md) · [실습지](lab.md) · [예제 색인](examples/README.md)

[별도 과제 안내](project_brief.md) · [기존 평가 안내](rubric.md) · [기존 발표 안내](demo_outline.md)는 옛 링크를 위해 남긴 안내문이다.

## 완료 기준과 다음 수업

- [ ] 1차시: 할 일 세 개를 추가하고 하나를 완료, 다른 하나를 삭제한 뒤 새로고침해도 남은 두 줄과 흐린 한 줄이 그대로다.
- [ ] 2차시: `#done`을 직접 입력·새로고침·뒤로 가기해도 맞는 화면이 열리고, `#abc`에서는 전체가 보인다.
- [ ] 2차시: `#done` 화면 캡처 1장을 냈다.
- [ ] 2차시: React 화면에 '남은 할 일 N개'가 보이고 완료할 때마다 바뀐다.

localStorage는 주소(출처)마다 따로다. 수업 뒤 GitHub Pages 주소에서 열면 localhost에서 저장한 목록은 보이지 않고 빈 목록에서 시작한다.

이번 주의 Todo·hash·React는 기말 문제은행에 없다. 문제은행의 `w14_rest_edit`(PATCH·DELETE 중 한 요청)는 13주 2일차에 배운 요청이며 기말 범위에 그대로 있다. 연습 방법은 [실습지의 기말 대비 선택 연습](lab.md#기말-대비-선택-연습)에 있다. 15주는 기말 개인 실기다.

여러 화면을 `section`으로 나눠 고르는 방법과 방명록 API를 한 페이지에 합치는 방법은 [hash SPA 특강](../../specials/hash_spa/README.md)에서 이어서 다룬다(선택).

## 공식 참고 자료

- [MDN Location.hash](https://developer.mozilla.org/ko/docs/Web/API/Location/hash) · [MDN hashchange 이벤트](https://developer.mozilla.org/ko/docs/Web/API/Window/hashchange_event)
- [MDN 체크박스 입력](https://developer.mozilla.org/ko/docs/Web/HTML/Element/input/checkbox) · [MDN Date.now()](https://developer.mozilla.org/ko/docs/Web/JavaScript/Reference/Global_Objects/Date/now)
- [React 공식 문서 · 빠르게 시작하기](https://ko.react.dev/learn)
