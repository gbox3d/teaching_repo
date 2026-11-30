---
marp: true
theme: default
paginate: true
header: "웹프로그래밍 · 14주차"
footer: "SPA · hash · React"
---

# Todo 앱으로 배우는 SPA 기법과 React 소개

| 차시 | 만드는 것 | 새로 쓰는 것 |
|---|---|---|
| 1차시 | 추가·완료·삭제가 새로고침 뒤에도 남는 할 일 목록 | 할 일 객체(`id`·`text`·`done`), `Date.now()`, 체크 상자와 `change` |
| 2차시 | 주소의 `#` 뒤 값으로 고르는 전체·할 일·완료 화면, 같은 목록의 React판 | `location.hash`, `hashchange`, React 컴포넌트와 `React.useState` |

서버와 `fetch`는 쓰지 않는다. 각 차시는 강의·시연 60분과 실습 30분이다. 결과물은 `#done` 화면 캡처 1장이다.

[예제 색인](examples/README.md) · [실습지](lab.md)

---

## 1차시 · 0–5분 · 준비

새 저장소 `web-week14`를 열고 정적 서버를 켠다. 14주는 13주 완성본에서 이어 가지 않는다.

```powershell
node server.mjs
```

`http://localhost:8000/`이 열리면 준비가 끝난다. Console에 `favicon.ico`의 404 한 줄은 괜찮다.

---

## 1차시 · 5–15분 · 페이지 이동과 다시 그리기

| | 13주 방명록 | 이번 주 할 일 목록 |
|---|---|---|
| 메뉴·버튼을 누르면 | HTML을 다시 받는다(Network의 Document) | HTML은 그대로, 목록만 다시 그린다 |
| 화면의 근거 | 서버에 저장된 글 | 브라우저의 배열 `todos` |

한 HTML 안에서 화면을 바꾸는 앱을 한 페이지 앱(SPA)이라 한다.

[ex01 할 일 목록 그리기](examples/day1/ex01_todo_list/index.html)

---

## 1차시 · 15–30분 · 할 일 객체와 `showList()`

```js
todos.push({ id: Date.now(), text: text, done: false });
showList();
```

`showList()`는 목록을 비우고 배열을 처음부터 그린다. 빈칸 1의 자리는 `for` 안의 끝이다.

```js
label.append(checkbox);
label.append(' ' + todo.text);
if (todo.done) li.classList.add('w3-opacity');
list.append(li);
```

`id`는 할 일마다 붙인 이름표다. 13주 방명록의 글 번호, 2차시 React의 `key`와 같은 역할을 한다.

---

## 1차시 · 30–45분 · 완료와 삭제는 `id`로

```js
checkbox.addEventListener('change', function () {
  const index = findTodoIndex(todo.id);
  todos[index].done = checkbox.checked;   // 빈칸 2
  saveList();
  showList();
});
```

삭제(빈칸 3)도 `findTodoIndex(todo.id)`로 위치를 얻고 `todos.splice(index, 1)` 뒤 저장하고 다시 그린다. `findTodoIndex(id)`는 제공 함수다. 기말 `w10_list_delete` 문항은 문자열 배열을 위치 `i`로 지운다.

[ex02 완료와 삭제](examples/day1/ex02_todo_done/index.html)

---

## 1차시 · 45–55분 · 저장과 복원

| 함수 | 부르는 때 | 하는 일 |
|---|---|---|
| `loadList()` | 페이지를 열 때 한 번 | `week14-ex03-todos`를 읽어 `todos`에 넣는다. 값이 망가졌으면 빈 목록 |
| `saveList()` | 배열을 바꿀 때마다 | `JSON.stringify(todos)`를 저장한다 |

11주 방명록과 같은 이름·구조다. 학생은 빈칸 2·3 안에서 `saveList();`를 부른다.

[ex03 저장하는 할 일 목록](examples/day1/ex03_todo_save/index.html)

---

## 1차시 · 55–60분 · 실습 안내

`ex03_todo_save`의 `index.html`과 `app.start.js`를 `web-week14`에 복사하고 `app.start.js`를 `app.js`로 바꾼다.

| 실습 30분 | 빈칸 | 확인 |
|---|---|---|
| 0–10분 | 1 · `showList()`의 `for` 안 4줄 | 추가한 할 일이 목록 끝에 보인다 |
| 10–17분 | 2 · `change` 리스너 3줄 | 완료하면 흐려지고 새로고침 뒤에도 흐리다 |
| 17–24분 | 3 · 삭제 리스너 4줄 | 누른 줄만 사라진다 |
| 24–30분 | 확인 | 시험 삼아 넣은 할 일을 지우고 세 개 추가 → 하나 완료 → 다른 하나 삭제 → 새로고침 |

[실습 페이지](https://github.com/gbox3d/teaching_repo/tree/main/web_programming/weeks/week14_project_presentation) · [실습지](lab.md)

---

## 2차시 · 0–5분 · 준비

`web-week14`의 `index.html`과 `app.js`를 `day2/web-week14/`의 `index.html`과 `app.start.js`(이름을 `app.js`로)로 바꾼다. 1차시 빈칸은 채워져 있다.

1차시를 못 끝낸 학생도 같은 파일에서 시작한다. 저장 키가 달라 1차시에 넣은 할 일은 보이지 않는다. 메뉴 세 개가 생기고, 아직은 어느 메뉴를 눌러도 모든 할 일이 보인다.

---

## 2차시 · 5–15분 · `location.hash`와 `hashchange`

```js
activeButton.addEventListener('click', function () {
  location.hash = 'active';        // 주소 끝이 #active가 된다
});
window.addEventListener('hashchange', showList);
```

주소의 `#` 뒤만 바뀌면 페이지를 다시 받지 않는다. 주소창에 직접 `#done`을 넣어도, 뒤로 가기를 눌러도 같은 `hashchange`가 온다.

[ex04 주소의 hash](examples/day2/ex04_hash/index.html)

---

## 2차시 · 15–30분 · 필터 화면과 남은 개수

| 주소 | `getFilter()` | 보이는 줄 |
|---|---|---|
| `#all`, `#abc`, 없음 | `'all'` | 전부 |
| `#active` | `'active'` | 흐리지 않은 줄 |
| `#done` | `'done'` | 흐린 줄 |

빈칸 4는 `isVisible(todo, filter)`의 `if` 두 줄, 빈칸 5는 `showList()` 끝에서 완료하지 않은 할 일을 세는 5줄이다. 개수는 화면에 보이는 줄이 아니라 배열 전체에서 센다. 지금 메뉴의 `w3-blue`는 제공 함수 `showMenu(filter)`가 붙인다.

[ex05 할 일 필터](examples/day2/ex05_todo_filter/index.html) · [완성본](examples/day2/web-week14/index.html)

---

## 2차시 · 30–40분 · React 첫 화면

```html
<div id="root"></div>
<script src="https://cdnjs.cloudflare.com/ajax/libs/react/18.3.1/umd/react.development.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/react-dom/18.3.1/umd/react-dom.development.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/babel-standalone/7.29.13/babel.min.js"></script>
<script type="text/babel">
  function App() {
    const count = 3;
    return <p className="w3-panel w3-pale-blue">할 일 {count}개</p>;
  }
  ReactDOM.createRoot(document.getElementById('root')).render(<App />);
</script>
```

ex06을 줄인 코드다. JSX의 `{값}` 자리에 변수 값이 들어간다. Console의 React DevTools 안내와 Babel 경고는 오류가 아니다.

[ex06 React 첫 화면](examples/day2/ex06_react_hello/index.html)

---

## 2차시 · 40–50분 · 같은 목록을 React로

```js
const todosState = React.useState([]);
const todos = todosState[0];
const setTodos = todosState[1];
```

| 바닐라 JS | React |
|---|---|
| 배열을 바꾸고 `showList()`를 부른다 | 새 배열을 만들어 `setTodos(next)`에 넘기면 React가 다시 그린다 |
| `createElement`로 줄을 만든다 | `TodoItem`이 props로 할 일 하나를 받아 JSX를 돌려준다. 줄마다 `key={todos[i].id}` |

같은 배열을 `splice`로 지우거나 `todos[i].done`을 직접 바꿔 그 배열을 넘기면 다시 그리지 않는다. 빈칸 6은 남은 개수 4줄과 `<p>` 1줄이다.

[ex07 React 할 일 목록](examples/day2/ex07_react_todo/index.html)

---

## 2차시 · 50–55분 · React 문서와 대조

React 문서와 검색 결과는 다음 모양으로 쓴다. 학기 범위 밖 문법(구조 분해, `map`, 화살표 함수, spread, 단축 속성)이라 읽기만 한다.

```js
const [todos, setTodos] = useState([]);
const items = todos.map((todo) => <TodoItem key={todo.id} todo={todo} />);
setTodos([...todos, { id: Date.now(), text, done: false }]);
```

다음 단계는 Vite 같은 빌드 도구로 JSX를 미리 바꾸는 것이다. 이번 수업에서는 설치하지 않는다.

---

## 2차시 · 55–60분 · 실습 안내

| 실습 30분 | 할 일 | 확인 |
|---|---|---|
| 0–8분 | 빈칸 4 · `isVisible`의 `if` 2줄 | `#active`·`#done`에서 맞는 줄만 |
| 8–15분 | 빈칸 5 · 남은 개수 5줄 | 어느 화면에서도 같은 '남은 할 일 N개' |
| 15–22분 | 시험 삼아 넣은 할 일을 지우고 세 개 추가·하나 완료, 직접 `#done`, 뒤로 가기, 새로고침, `#abc` · 캡처 | `#done` 화면, '남은 할 일 2개', 주소창 |
| 22–30분 | 빈칸 6 · `react/index.html` | React 화면의 '남은 할 일 N개' |

[실습 페이지](https://github.com/gbox3d/teaching_repo/tree/main/web_programming/weeks/week14_project_presentation) · [실습지](lab.md) · [따라하기](walkthrough.md)

---

# 정리와 다음 수업

- 1차시: 상태(배열)를 바꾸고 다시 그리기, `id`로 찾기, 저장과 복원
- 2차시: 주소의 hash로 화면 고르기, React의 상태와 컴포넌트

이번 주의 Todo·hash·React는 기말 문제은행에 없다. 문제은행의 `w14_rest_edit`(PATCH·DELETE 중 한 요청)는 13주 2일차에 배운 요청이며 기말 범위에 그대로 있다.

15주는 기말 개인 실기다. [기말 대비 선택 연습](lab.md#기말-대비-선택-연습)
