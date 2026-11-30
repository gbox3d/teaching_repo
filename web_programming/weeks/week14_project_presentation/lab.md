# 14주차 실습 · 할 일 목록 만들기

[실습 페이지](https://github.com/gbox3d/teaching_repo/tree/main/web_programming/weeks/week14_project_presentation)

두 차시 모두 강의·시연 60분 뒤 학생 실습 30분이다. 새 저장소 `web-week14`와 정적 서버는 수업 전에 준비하고, GitHub 업로드는 수업 뒤에 한다. 학생은 아래 표의 빈칸만 쓴다. 저장 값 검사, `findTodoIndex(id)`, `getFilter()`, 메뉴 표시, 폼 제출은 제공 코드다. 기말 REST 문항 연습은 끝의 [기말 대비 선택 연습](#기말-대비-선택-연습)에 있다. [예제 색인](examples/README.md) · [따라하기](walkthrough.md)

## 시작 파일

`day1/`·`day2/`로 시작하는 경로는 14주 `examples/` 아래 기준이고, `web-week14`는 학생이 만드는 저장소다.

- 1차시: 새 저장소 `web-week14`에 `day1/ex03_todo_save/`의 `index.html`과 `app.start.js`를 복사하고 `app.start.js`를 `app.js`로 바꿔 시작한다.
- 2차시: `day2/web-week14/`의 `index.html`과 `app.start.js`(1차시 빈칸까지 채운 상태)로 바꿔 시작한다. `app.start.js`는 이름을 `app.js`로 바꿔 1차시 `app.js`를 덮어쓴다. 1차시를 못 끝낸 학생도 같은 시작점에서 2차시를 한다. 저장 키가 달라(`week14-ex03-todos` → `week14-todos`) 1차시에 넣은 할 일은 보이지 않는다.
- 빈칸 6: `day2/ex07_react_todo/index.start.html`을 `web-week14` 안의 `react/index.html`로 복사해 연다. CDN만 읽으므로 다른 파일이 필요 없다.

시작 틀은 Console 오류 없이 열린다. 1차시 시작 틀은 할 일을 추가해도 목록이 비어 보이고(빈칸 1), 2차시 시작 틀은 어느 메뉴에서도 모든 할 일이 보이며 남은 개수 자리가 비어 있다(빈칸 4·5).

## 실습 시간표와 빈칸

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

## 빈칸 힌트

- 빈칸 1: 문자열도 `append`로 붙일 수 있다. 체크 상자 뒤에 `' ' + todo.text`를 붙이면 글자와 상자 사이가 한 칸 띈다.
- 빈칸 2·3: 배열을 바꾼 뒤 `saveList();`와 `showList();`를 이 순서로 부른다. 위치는 `findTodoIndex(todo.id)`로 얻는다. 리스너 안에서 `id`만 쓰면 `todo.id`가 아니라 없는 변수다.
- 빈칸 4: `filter`에는 `getFilter()`가 돌려준 `'all'`·`'active'`·`'done'`이 들어 있다. `#`는 붙어 있지 않다. 조건이 맞으면 `return`으로 `todo.done === false` 같은 비교 결과를 돌려준다.
- 빈칸 5: 10주처럼 `for`로 `todos` 전체를 돌며 `done`이 `false`인 것만 센다. 화면에 보이는 줄이 아니라 배열 전체를 센다.
- 빈칸 6: 빈칸 5와 같은 `for`·`if`를 `return` 앞에 쓴다. JSX에서는 값을 `{left}`로 넣는다.

## 제출

캡처 1장: 할 일 세 개 중 하나를 완료한 뒤 **완료**를 누른 `web-week14` 화면. 완료한 한 줄, '남은 할 일 2개', 주소창의 `#done`이 보여야 한다. localhost 화면도 인정한다.

수업 뒤 `web-week14` 전체(`react/index.html` 포함)를 commit·push하고 Pages 주소에서 연다. localStorage는 주소(출처)마다 따로라 Pages에서는 빈 목록에서 시작한다. Pages에서 할 일을 다시 추가해 `#done`과 React 화면을 확인한다.

## 막혔을 때

| 증상 | 확인할 것 |
|---|---|
| 수업 뒤 Pages 주소에 바뀐 화면이 아직 없다 | 배포가 끝난 뒤 반영된다. localhost 화면과 GitHub **Commits** 탭을 남기고 다음 수업 준비 시간에 Pages를 확인한다 |
| Console에 `Failed to load resource: the server responded with a status of 404 (Not Found)` 한 줄 | `favicon.ico`면 브라우저가 탭 아이콘을 찾으려고 보낸 요청이라 괜찮다([서버 사용 안내](../../tools/static-server/README.md#터미널에-찍히는-줄-읽기)). `app.js`면 파일 이름(`app.start.js`를 `app.js`로 바꿨는지)을 본다 |
| 1차시 시작 틀에서 추가해도 목록이 비어 있다 | 빈칸 1을 아직 쓰지 않았다. 저장은 되므로 DevTools **Application › Local storage**의 `week14-ex03-todos`에 값이 쌓인다 |
| 삭제를 누르면 Console에 `Uncaught ReferenceError: id is not defined`(app.js:줄 번호) | 빈칸 3에서 `findTodoIndex(id)`라고 썼다. `findTodoIndex(todo.id)`로 고친다 |
| 완료·삭제는 되는데 새로고침하면 되돌아간다 | 빈칸 2·3에 `saveList();`가 빠졌다 |
| 빈칸 4를 채웠는데도 모든 화면에 전부 보인다 | 먼저 빈칸을 쓴 파일이 `app.js`인지 본다. 다음으로 `filter === '#active'`처럼 `#`를 붙였는지 본다. `filter`에는 `'active'`가 들어 있다 |
| 2차시 시작 뒤 메뉴를 눌러도 주소의 `#` 뒤가 바뀌지 않고, 파란 메뉴와 남은 개수가 없다 | `app.start.js`를 `app.js`로 바꾸지 않아 1차시 `app.js`가 읽히고 있다. Console 오류는 나지 않는다. 이름을 바꿔 덮어쓴다 |
| React 화면에 '남은 할 일 $2개'처럼 `$`가 보인다 | JSX에 템플릿 문자열처럼 `${left}`를 썼다. `{left}`로 고친다. Console 오류는 나지 않는다 |
| React에서 삭제·완료를 눌러도 화면이 그대로이고 Console 오류도 없다 | 같은 배열을 `splice`로 지우거나 `todos[i].done`을 직접 바꾼 뒤 그 배열을 `setTodos`에 넘겼다. `for`로 새 배열에 옮겨 담아 넘긴다(완성본의 `removeTodo`·`toggleTodo` 참고) |
| Console에 빨간 줄 `Warning: Each child in a list should have a unique "key" prop.` | JSX를 `items`에 `push`할 때 `key={todos[i].id}`가 빠졌다 |
| React 화면이 비어 있고 Console에 안내·경고 두 줄 말고 빨간 줄이 있다(예: React 주소가 막히면 `Uncaught TypeError: ReactDOM.createRoot is not a function`) | 먼저 **Network**에서 CDN 세 주소가 모두 200인지 본다. 하나라도 실패했으면 실습실 망 문제이므로 강의자에게 알린다. 세 주소가 모두 200이면 JSX를 고친다 |
| React Console에 `Download the React DevTools…`와 `You are using the in-browser Babel transformer…` | 정상일 때도 나오는 안내와 경고다. 오류가 아니다 |

이번 주의 Todo·hash·React는 기말 문제은행에 없다. 문제은행의 `w14_rest_edit`(PATCH·DELETE 중 한 요청)는 13주 2일차에 배운 요청이며 기말 범위에 그대로 있다.

## 기말 대비 선택 연습

수업 시간 밖의 선택 연습이다. 15주 문제은행의 `w14_rest_edit`는 방명록 글 하나에 PATCH 또는 DELETE 요청 한 개의 `fetch` 코드를 쓴다. 기말 E(REST) 문항은 [15주 안내](../week15_final_exam/README.md)대로 GET·POST·PATCH·DELETE 중 한 요청이다.

1. 13주 [ex03_update/app.js](../week13_guestbook_crud/examples/day2/ex03_update/app.js)의 PATCH 요청(제출 리스너 안 `method: 'PATCH'`)과 [ex04_delete/app.js](../week13_guestbook_crud/examples/day2/ex04_delete/app.js)의 `deleteEntry` 안 DELETE 요청을 읽고, 대상 URL·`method`·`headers`·`body`를 요청마다 적는다.
2. 15주 [w14_rest_edit](../week15_final_exam/examples/w14_rest_edit/README.md)의 공개 연습본에서 `requestPatch(url, message)`의 TODO를 채우고, 같은 글 번호로 다시 조회해 수정 결과를 확인한다. 설정과 공개 키 입력은 그 README를 따른다.
3. 연습에는 자기 태그로 쓴 글만 쓴다. PATCH 200의 빈 배열이나 DELETE 204만으로 성공을 판단하지 않고 같은 번호로 다시 조회한다.
