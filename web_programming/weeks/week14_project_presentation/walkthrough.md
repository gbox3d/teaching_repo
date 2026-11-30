[실습 페이지](https://github.com/gbox3d/teaching_repo/tree/main/web_programming/weeks/week14_project_presentation)

# 14주차 따라하기 · 할 일 목록 만들기

두 차시 모두 강의·시연 60분 뒤 학생 실습 30분이다. 새 저장소 `web-week14`에 할 일 목록 한 페이지를 만든다. 1차시가 끝나면 추가·완료·삭제가 새로고침 뒤에도 남고, 2차시가 끝나면 주소의 `#` 뒤 값으로 전체·할 일·완료 화면을 고르며 같은 목록의 React판이 생긴다. 끝에 완성본 `index.html`과 `app.js` 전문을 싣는다.

## 1. 수업 전 준비

GitHub에서 새 저장소 `web-week14`를 만들고(Public, README 추가하지 않음) PC에 같은 이름의 폴더를 VS Code로 연다. 14주는 13주 완성본에서 이어 가지 않는다. 교재 저장소의 [14주 예제](examples/README.md)와 [정적 서버](../../tools/static-server/README.md)의 `server.mjs`를 준비한다.

현재 폴더: `web-week14`

```powershell
node server.mjs
```

**예상 결과**: `http://localhost:8000/`이 열린다. 아직 `index.html`이 없으면 `server.mjs`만 있는 파일 목록이 보인다. 강의자 시연 예제는 `teaching_repo` 폴더에서 `node web_programming/tools/static-server/server.mjs web_programming 8111`로 연다.

Console에 `favicon.ico`의 404 빨간 줄(`Failed to load resource: the server responded with a status of 404 (Not Found)`) 하나가 보일 수 있는데 괜찮다([서버 사용 안내](../../tools/static-server/README.md#터미널에-찍히는-줄-읽기)).

## 2. 학생이 쓰는 빈칸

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

## 3. 1차시 · 한 페이지에서 다시 그리는 할 일 목록

1. 강의자가 13주 `web-week13`의 메뉴를 누르며 DevTools **Network**에서 HTML(Document)이 매번 새로 오는 것을 보인다. 이어서 [ex01](examples/day1/ex01_todo_list/index.html)에서 할 일을 추가하면 Document 요청 없이 목록만 바뀐다.
   **예상 결과**: 13주는 메뉴마다 Document 한 줄, ex01은 추가해도 Document 요청이 없다.
2. ex01에서 '예제 열어 보기'의 체크 상자를 켠 뒤 할 일을 하나 더 추가한다.
   **예상 결과**: 켠 체크가 꺼진다. 배열의 `done`을 바꾸지 않았으므로 `showList()`가 배열대로 다시 그렸다.
3. [ex02](examples/day1/ex02_todo_done/index.html)에서 체크 상자와 **삭제**를 눌러 본다.
   **예상 결과**: 완료한 줄이 흐려지고(`w3-opacity`), 삭제한 줄만 사라진다. 두 리스너 모두 `findTodoIndex(todo.id)`로 배열 위치를 찾는다.
4. [ex03](examples/day1/ex03_todo_save/index.html)에서 할 일을 추가하고 새로고침한다.
   **예상 결과**: 목록이 남는다. **Application › Local storage**의 `week14-ex03-todos`에 할 일 배열이 JSON 문자열로 있다.
5. 실습: `web-week14` 폴더에 `ex03_todo_save`의 `index.html`과 `app.start.js`를 복사하고 `app.start.js`의 이름을 `app.js`로 바꾼다. `http://localhost:8000/`을 연다.
   **예상 결과**: Console 오류 없이 열리지만 할 일을 추가해도 목록이 비어 있다.
6. 빈칸 1·2·3을 채운다. 시험 삼아 넣은 할 일을 지운 뒤 확인 순서(세 개 추가 → 하나 완료 → 완료하지 않은 다른 하나 삭제 → 새로고침)를 따른다.
   **예상 결과**: 남은 두 줄 중 완료한 한 줄이 흐리다.

## 4. 2차시 · 주소로 고르는 화면과 React 소개

1. 준비(0–5분): `web-week14`의 `index.html`과 `app.js`를 `day2/web-week14/`의 `index.html`과 `app.start.js`로 바꾼다. `app.start.js`는 이름을 `app.js`로 바꿔 1차시 `app.js`를 덮어쓴다. 저장 키가 달라(`week14-ex03-todos` → `week14-todos`) 1차시에 넣은 할 일은 보이지 않는다.
   **예상 결과**: 위에 메뉴 세 개가 있고, 어느 메뉴를 눌러도 모든 할 일이 보이며 남은 개수 자리가 비어 있다. 메뉴를 눌러도 주소의 `#` 뒤가 바뀌지 않으면 이름 바꾸기를 빠뜨린 것이다.
2. [ex04](examples/day2/ex04_hash/index.html)에서 버튼을 누르고, 뒤로 가기를 누르고, 주소창 끝을 직접 `#done`으로 고친다.
   **예상 결과**: `location.hash`가 바뀔 때마다 'hashchange N회'가 1씩 늘고 Network에는 Document 요청이 새로 생기지 않는다.
3. [ex05](examples/day2/ex05_todo_filter/index.html)에서 메뉴 버튼 세 개를 차례로 누르고 주소를 `#abc`로 고친다.
   **예상 결과**: 메뉴마다 맞는 줄만 보이고 지금 메뉴가 파랗다. `#abc`에서는 전체가 보이고 **전체**가 파랗다.
4. 강의자가 [ex06](examples/day2/ex06_react_hello/index.html)과 [ex07](examples/day2/ex07_react_todo/index.html)을 연다. CDN 세 줄, `<script type="text/babel">`, 컴포넌트 함수, `React.useState`를 본다.
   **예상 결과**: Console에 `Download the React DevTools…`(안내)와 `You are using the in-browser Babel transformer…`(경고) 두 줄이 보인다. 오류가 아니다.
5. 빈칸 4·5를 채운다.
   **예상 결과**: `#active`에서 흐리지 않은 줄만, `#done`에서 흐린 줄만 보이고 어느 화면에서도 '남은 할 일 N개'가 같다.
6. 시험 삼아 넣은 할 일을 지운다. 할 일 세 개를 추가하고 하나를 완료한 뒤 **완료** 메뉴를 누른다. 주소창에 직접 `#done`을 넣어 보고, 뒤로 가기와 새로고침, `#abc`도 해 본다. `#done` 화면을 캡처한다.
   **예상 결과**: 완료한 한 줄, '남은 할 일 2개', 주소창의 `#done`이 한 화면에 보인다.
7. 실습: `web-week14` 안에 `react` 폴더를 만들고 `day2/ex07_react_todo/index.start.html`을 `react/index.html`로 복사한다. `http://localhost:8000/react/`를 열고 빈칸 6을 채운다.
   **예상 결과**: 할 일을 완료할 때마다 '남은 할 일 N개'가 바뀐다.

## 5. 수업 뒤 업로드

현재 폴더: `web-week14`

```bash
git init
git add .
git commit -m "14주 할 일 목록"
git branch -M main
git remote add origin https://github.com/<아이디>/web-week14.git
git push -u origin main
```

**Settings › Pages**에서 main 브랜치를 배포하고 `https://<아이디>.github.io/web-week14/`을 연다.

**예상 결과**: localhost에서 저장한 목록은 보이지 않고 빈 목록에서 시작한다. localStorage는 주소(출처)마다 따로다. 할 일을 다시 추가해 `#done` 화면과 `react/` 화면을 확인한다.

## 6. 완성본 전문

아래 두 파일은 [day2/web-week14](examples/day2/web-week14/README.md)의 `index.html`·`app.js`와 같다. `react/index.html`은 [ex07_react_todo/index.html](examples/day2/ex07_react_todo/index.html)과 같은 파일이라 싣지 않는다.

### index.html

```html
<!doctype html>
<html lang="ko">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>web-week14 · 할 일 목록</title>
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/w3-css/4.1.0/w3.min.css">
  <script src="app.js" defer></script>
</head>
<body class="w3-light-grey">
  <header class="w3-container w3-teal w3-padding-16">
    <h1>할 일 목록</h1>
  </header>
  <main class="w3-content w3-padding">
    <section class="w3-container w3-card w3-white w3-margin-top">
      <form id="todo-form">
        <p>
          <label for="todo-text">할 일</label>
          <input id="todo-text" class="w3-input w3-border" type="text" maxlength="50">
        </p>
        <p><button class="w3-button w3-teal" type="submit">추가</button></p>
      </form>
      <p id="notice" class="w3-text-red" aria-live="polite"></p>
    </section>
    <section class="w3-container w3-card w3-white w3-margin-top">
      <nav class="w3-bar w3-margin-top" aria-label="목록 보기">
        <button class="w3-bar-item w3-button" id="all-button" type="button">전체</button>
        <button class="w3-bar-item w3-button" id="active-button" type="button">할 일</button>
        <button class="w3-bar-item w3-button" id="done-button" type="button">완료</button>
      </nav>
      <ul id="list" class="w3-ul"></ul>
      <p id="count" aria-live="polite"></p>
    </section>
  </main>
  <footer class="w3-container w3-center w3-text-grey w3-padding-16">
    <p><a href="react/index.html">React로 만든 할 일 목록</a> · student01</p>
  </footer>
</body>
</html>
```

### app.js

```js
const form = document.querySelector('#todo-form');
const textInput = document.querySelector('#todo-text');
const notice = document.querySelector('#notice');
const list = document.querySelector('#list');
const count = document.querySelector('#count');
const allButton = document.querySelector('#all-button');
const activeButton = document.querySelector('#active-button');
const doneButton = document.querySelector('#done-button');
const storageKey = 'week14-todos';
let todos = [];

// 제공 코드: 저장 값이 손상되어도 빈 목록으로 연다.
function loadList() {
  try {
    const saved = localStorage.getItem(storageKey);
    if (saved === null) return;
    const restored = JSON.parse(saved);
    if (!Array.isArray(restored)) throw new Error('배열 형식 오류');
    for (let i = 0; i < restored.length; i++) {
      const todo = restored[i];
      if (todo === null || typeof todo.id !== 'number' || typeof todo.text !== 'string' || typeof todo.done !== 'boolean') {
        throw new Error('필드 형식 오류');
      }
    }
    todos = restored;
  } catch {
    notice.textContent = '저장 값을 불러올 수 없습니다. 할 일을 추가하면 새 목록으로 저장합니다.';
  }
}

// 제공 코드
function saveList() {
  try {
    localStorage.setItem(storageKey, JSON.stringify(todos));
    notice.textContent = '';
  } catch {
    notice.textContent = '저장하지 못했습니다. 브라우저 저장 권한이나 여유 공간을 확인하세요.';
  }
}

// 제공 코드: id가 같은 할 일의 배열 위치. 없으면 -1
function findTodoIndex(id) {
  for (let i = 0; i < todos.length; i++) {
    if (todos[i].id === id) {
      return i;
    }
  }
  return -1;
}

// 제공 코드: 주소의 # 뒤 값으로 보기를 고른다. 모르는 값이면 전체
function getFilter() {
  if (location.hash === '#active') return 'active';
  if (location.hash === '#done') return 'done';
  return 'all';
}

// 제공 코드: 지금 보기의 메뉴 버튼에 w3-blue
function showMenu(filter) {
  allButton.classList.remove('w3-blue');
  activeButton.classList.remove('w3-blue');
  doneButton.classList.remove('w3-blue');
  if (filter === 'all') allButton.classList.add('w3-blue');
  if (filter === 'active') activeButton.classList.add('w3-blue');
  if (filter === 'done') doneButton.classList.add('w3-blue');
}

function isVisible(todo, filter) {
  if (filter === 'active') return todo.done === false;
  if (filter === 'done') return todo.done === true;
  return true;
}

function showList() {
  const filter = getFilter();
  showMenu(filter);
  list.innerHTML = '';
  for (let i = 0; i < todos.length; i++) {
    const todo = todos[i];
    if (isVisible(todo, filter)) {
      const li = document.createElement('li');
      const label = document.createElement('label');
      const checkbox = document.createElement('input');
      checkbox.type = 'checkbox';
      checkbox.className = 'w3-check';
      checkbox.checked = todo.done;
      const removeButton = document.createElement('button');
      removeButton.type = 'button';
      removeButton.className = 'w3-button w3-small w3-right';
      removeButton.textContent = '삭제';
      li.append(label);
      li.append(removeButton);

      checkbox.addEventListener('change', function () {
        const index = findTodoIndex(todo.id);
        todos[index].done = checkbox.checked;
        saveList();
        showList();
      });

      removeButton.addEventListener('click', function () {
        const index = findTodoIndex(todo.id);
        todos.splice(index, 1);
        saveList();
        showList();
      });

      label.append(checkbox);
      label.append(' ' + todo.text);
      if (todo.done) li.classList.add('w3-opacity');
      list.append(li);
    }
  }

  let left = 0;
  for (let i = 0; i < todos.length; i++) {
    if (todos[i].done === false) left = left + 1;
  }
  count.textContent = `남은 할 일 ${left}개`;
}

form.addEventListener('submit', function (event) {
  event.preventDefault();
  const text = textInput.value.trim();
  if (text === '') {
    notice.textContent = '할 일을 입력하세요.';
    textInput.focus();
    return;
  }
  todos.push({ id: Date.now(), text: text, done: false });
  saveList();
  showList();
  form.reset();
  textInput.focus();
});

allButton.addEventListener('click', function () {
  location.hash = 'all';
});
activeButton.addEventListener('click', function () {
  location.hash = 'active';
});
doneButton.addEventListener('click', function () {
  location.hash = 'done';
});
window.addEventListener('hashchange', showList);

loadList();
showList();
```
