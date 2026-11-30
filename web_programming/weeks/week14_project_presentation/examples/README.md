# 14주차 예제 · Todo 앱으로 배우는 SPA 기법과 React 소개

서버 없이 할 일 목록 한 페이지를 만든다. 1차시는 배열 상태를 바꾸고 `showList()`로 다시 그리며 localStorage에 저장한다. 2차시는 주소의 `#` 뒤 값으로 화면을 고르고, 같은 목록을 React로 만든다. `fetch`와 방명록 API는 쓰지 않는다.

| 예제 | 차시·구간 | 구분 | 열면 보이는 것 | 학생 빈칸 |
|---|---|---|---|---|
| [day1/ex01_todo_list](day1/ex01_todo_list/README.md) · [화면](day1/ex01_todo_list/index.html) | 1차시 5–30분 | 강의자 시연 | 예시 두 줄, 추가하면 목록 끝에 한 줄 | 빈칸 1 참고 |
| [day1/ex02_todo_done](day1/ex02_todo_done/README.md) · [화면](day1/ex02_todo_done/index.html) | 1차시 30–45분 | 강의자 시연 | 체크 상자로 완료(흐림), 줄마다 삭제 | 빈칸 2·3 참고 |
| [day1/ex03_todo_save](day1/ex03_todo_save/README.md) · [화면](day1/ex03_todo_save/index.html) | 1차시 45–55분, 실습 | 시연·필수 실습 시작점 | 새로고침해도 남는 목록 | `app.start.js`의 빈칸 1·2·3 |
| [day2/ex04_hash](day2/ex04_hash/README.md) · [화면](day2/ex04_hash/index.html) | 2차시 5–15분 | 강의자 시연 | 버튼으로 바뀌는 `location.hash`와 `hashchange` 횟수 | 없음 |
| [day2/ex05_todo_filter](day2/ex05_todo_filter/README.md) · [화면](day2/ex05_todo_filter/index.html) | 2차시 15–30분 | 강의자 시연 | 전체·할 일·완료 메뉴와 남은 개수(고정 예시 배열) | 빈칸 4·5 참고 |
| [day2/ex06_react_hello](day2/ex06_react_hello/README.md) · [화면](day2/ex06_react_hello/index.html) | 2차시 30–40분 | 강의자 시연 | React가 그린 상자 하나 | 없음 |
| [day2/ex07_react_todo](day2/ex07_react_todo/README.md) · [화면](day2/ex07_react_todo/index.html) | 2차시 40–50분, 실습 | 시연·필수 실습 | React로 만든 할 일 목록 | `index.start.html`의 빈칸 6 |
| [day2/web-week14](day2/web-week14/README.md) · [화면](day2/web-week14/index.html) | 2차시 15–30분, 실습 | 완성본·필수 실습 시작점 | 저장하는 할 일 목록과 hash 필터, React판 링크 | `app.start.js`의 빈칸 4·5 |

ex01·ex02·ex05는 저장하지 않아 새로고침하면 예시 배열로 돌아간다. 저장 키는 ex03이 `week14-ex03-todos`, `web-week14`가 `week14-todos`라 같은 localhost에서 열어도 섞이지 않는다.

## 외부 파일

모든 화면은 [W3.CSS 4.1.0](https://cdnjs.cloudflare.com/ajax/libs/w3-css/4.1.0/w3.min.css)을 CDN에서 읽는다. 완료한 줄은 `w3-opacity`로 흐리게, 지금 메뉴는 `w3-blue`로 표시한다. 별도 CSS는 없다.

React 예제(ex06·ex07·`web-week14/react`)는 다음 세 주소를 CDN에서 읽는다. 설치·빌드는 하지 않는다. 배치와 Console에 보이는 줄은 [ex06 README](day2/ex06_react_hello/README.md)에 있다.

- [React 18.3.1](https://cdnjs.cloudflare.com/ajax/libs/react/18.3.1/umd/react.development.js)
- [ReactDOM 18.3.1](https://cdnjs.cloudflare.com/ajax/libs/react-dom/18.3.1/umd/react-dom.development.js)
- [Babel 7.29.13](https://cdnjs.cloudflare.com/ajax/libs/babel-standalone/7.29.13/babel.min.js)

## 조립표

`web-week14/app.js`의 각 부분이 어느 예제에서 왔는지 보여 준다.

| `web-week14/app.js`의 부분 | 처음 나오는 예제 | 학생이 쓰는 줄 |
|---|---|---|
| 할 일 객체 `{ id: Date.now(), text: text, done: false }`, 폼 제출 | ex01 | 없음 |
| `showList()`의 줄 만들기(체크 상자, 글자, `w3-opacity`, `list.append`) | ex01 | 빈칸 1 |
| `findTodoIndex(id)`, 완료 `change`, 삭제 `splice` | ex02 | 빈칸 2·3 |
| `loadList()`·`saveList()`와 저장 값 검사 | ex03 | 없음(빈칸 2·3 안의 `saveList();`) |
| 메뉴 버튼의 `location.hash = …`, `window.addEventListener('hashchange', showList)` | ex04(`hashchange`), ex05(`showList` 연결) | 없음 |
| `getFilter()`·`showMenu(filter)` | ex05 | 없음 |
| `isVisible(todo, filter)` | ex05 | 빈칸 4 |
| 남은 개수 `left`와 `count.textContent` | ex05 | 빈칸 5 |

`web-week14/react/index.html`은 `ex07_react_todo/index.html`과 같은 파일이다. 저장소 루트에서 `git hash-object`로 두 해시가 같은지 본다.

## 13주와 달라진 것

| 13주 `web-week13` | 14주 `web-week14` |
|---|---|
| 방명록 세 페이지(`index.html`·`about.html`·`guestbook.html`), 메뉴마다 HTML을 다시 받는다 | 할 일 목록 한 페이지, 메뉴는 주소의 `#` 뒤만 바꾼다 |
| 서버(방명록 API)에 저장, `fetch`·`await` | 브라우저 localStorage에 저장, `fetch` 없음 |
| 글 번호 `id`는 서버가 만든다 | 할 일 `id`는 `Date.now()`로 브라우저가 만든다 |
| `config.json`의 주소·공개 키·방명록 번호 | 설정 파일 없음 |
