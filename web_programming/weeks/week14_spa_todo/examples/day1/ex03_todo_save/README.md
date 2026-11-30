# ex03 저장하는 할 일 목록

1차시 45–55분 시연과 1차시 실습의 시작점이다. ex02에 11주와 같은 이름·구조의 `loadList()`·`saveList()`를 더해 새로고침해도 목록이 남는다. 저장 키는 `week14-ex03-todos`다. [실습 화면](index.html) · [완성 app.js](app.js) · [시작 틀 app.start.js](app.start.js)

## 조작 순서

1. 시험 삼아 넣은 할 일을 지우고, 할 일 세 개('장보기', '빨래', '설거지')를 추가한다.
2. '장보기'를 완료한다. 그 줄이 흐려진다.
3. 완료하지 않은 '빨래'를 삭제한다.
4. 새로고침한다. 남은 두 줄 중 완료한 '장보기'만 흐리다.

DevTools **Application › Local storage**에서 `week14-ex03-todos`의 값이 `[{"id":…,"text":"장보기","done":true},…]` 모양인지 본다. 값을 일부러 망가뜨리고 새로고침하면 '저장 값을 불러올 수 없습니다. 할 일을 추가하면 새 목록으로 저장합니다.'가 보이고 빈 목록으로 열린다.

## 1차시 실습 시작

새 저장소 `web-week14`에 이 폴더의 `index.html`과 `app.start.js`를 복사하고 `app.start.js`의 이름을 `app.js`로 바꾼다. 시작 틀은 Console 오류 없이 열린다. 다만 할 일을 추가해도 목록이 비어 보인다. 저장은 되고 그리기 네 줄이 빠져 있기 때문이다.

| 빈칸 | 자리 | 줄 수 |
|---|---|---|
| 1 | `showList()`의 `for` 안 끝 | 4줄 |
| 2 | 체크 상자 `change` 리스너 안. 첫 줄 `const index = findTodoIndex(todo.id);`는 제공 | 3줄 |
| 3 | 삭제 버튼 `click` 리스너 안 | 4줄 |

`loadList()`의 저장 값 검사, `saveList()`, `findTodoIndex(id)`, 폼 제출은 제공 코드다.
