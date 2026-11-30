# ex07 React 할 일 목록

2차시 40–50분 강의자 시연과 2차시 실습 빈칸 6의 자리다. 1차시와 같은 할 일 목록(추가·완료·삭제, 남은 개수)을 React로 만든다. 저장과 hash 필터는 넣지 않는다. [완성 화면](index.html) · [시작 틀 화면](index.start.html)

CDN 세 줄과 `text/babel` 블록의 배치는 [ex06](../ex06_react_hello/README.md#파일-구성)과 같다. `index.html`은 완성본 `web-week14/react/index.html`과 같은 파일이다.

## 바닐라 JS와 비교

| 1·2차시의 바닐라 JS | React |
|---|---|
| `let todos = [];`에 바로 `push`·`splice` | `const todosState = React.useState([]);`에서 `todos`(값)와 `setTodos`(바꾸는 함수)를 꺼낸다 |
| 배열을 바꾼 뒤 `showList()`를 직접 부른다 | 새 배열을 만들어 `setTodos(새 배열)`에 넘기면 React가 다시 그린다 |
| `createElement`·`append`로 줄을 만든다 | `TodoItem` 컴포넌트가 JSX로 한 줄을 돌려준다. 할 일 하나는 props(`props.todo`)로 넘긴다 |
| `id`로 위치를 찾아 고친다 | 같은 `id`를 줄마다 `key={todos[i].id}`로 붙인다 |

새 배열은 `for`로 옮겨 담아 만든다. 같은 배열을 `splice`로 지우거나 `todos[i].done`을 직접 바꾼 뒤 그 배열을 `setTodos`에 넘기면 React가 바뀐 것이 없다고 보고 다시 그리지 않는다. 추가에서는 입력 칸을 비우는 `setText('')`가 따로 다시 그려 같은 실수가 가려진다.

## 조작 순서

1. **할 일**에 '장보기', '빨래', '설거지'를 차례로 추가한다. '남은 할 일 3개'.
2. '빨래'를 완료한다. 그 줄이 흐려지고 '남은 할 일 2개'.
3. '장보기'를 삭제한다. '남은 할 일 1개'.

새로고침하면 빈 목록으로 돌아간다. Console에는 [ex06](../ex06_react_hello/README.md#console에-보이는-줄)과 같은 안내 두 줄만 보인다.

## 빈칸 6

`web-week14` 저장소에 `react` 폴더를 만들고 [index.start.html](index.start.html)을 `react/index.html`로 복사해 연다. CDN만 읽으므로 다른 파일은 필요 없다. 시작 틀에서도 추가·완료·삭제는 된다.

| 자리 | 쓸 것 |
|---|---|
| `TodoApp` 안 `return` 앞 | 완료하지 않은 할 일을 `left`에 세는 4줄(2차시 빈칸 5와 같은 `for`·`if`) |
| JSX의 `</ul>` 아래 | `<p>남은 할 일 {left}개</p>` 1줄 |

JSX에서는 값을 `{left}`로 넣는다. 템플릿 문자열처럼 `${left}`로 쓰면 오류 없이 화면에 '남은 할 일 $2개'처럼 `$`가 붙는다.
