# ex05 할 일 필터

2차시 15–30분 강의자 시연이다. 고정 예시 배열 네 개를 주소의 hash에 따라 전체·할 일·완료로 골라 그리고 남은 개수를 센다. 추가·삭제·저장은 없다. [실습 화면](index.html) · [app.js](app.js)

## 조작 순서

1. 열면 메뉴 **전체**가 파랗고(`w3-blue`) 네 줄이 모두 보인다. '남은 할 일 2개'.
2. **할 일**을 누른다. 주소가 `#active`가 되고 흐리지 않은 두 줄만 보인다.
3. 그 화면에서 '예제 열어 보기'를 완료한다. 그 줄이 목록에서 빠지고 '남은 할 일 1개'가 된다.
4. **완료**를 누른다. 흐린 세 줄만 보인다.
5. 주소창 끝을 `#abc`로 고친다. 모르는 주소라 전체가 보이고 메뉴는 **전체**가 파랗다. 주소는 `#abc` 그대로다.
6. 뒤로 가기를 누른다. `#done` 화면으로 돌아간다.

새로고침하면 처음 배열로 돌아가고, 주소의 hash에 맞는 화면이 열린다.

## 빈칸 4·5와 같은 줄

`getFilter()`·`showMenu(filter)`는 제공 코드다. `showList()`는 `isVisible(todo, filter)`가 `true`인 할 일만 그린다. 완료 리스너는 화면의 줄 번호가 아니라 `findTodoIndex(todo.id)`로 배열 위치를 찾으므로 걸러 낸 화면에서도 맞는 할 일을 고친다.

```js
function isVisible(todo, filter) {
  if (filter === 'active') return todo.done === false;
  if (filter === 'done') return todo.done === true;
  return true;
}
```

```js
let left = 0;
for (let i = 0; i < todos.length; i++) {
  if (todos[i].done === false) left = left + 1;
}
count.textContent = `남은 할 일 ${left}개`;
```

`filter` 값은 `getFilter()`가 돌려준 `'active'`·`'done'`·`'all'`이다. `'#active'`와 비교하면 조건이 맞지 않아 모든 화면에 전부 보인다.
