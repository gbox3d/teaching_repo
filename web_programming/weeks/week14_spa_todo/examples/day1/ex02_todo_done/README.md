# ex02 완료와 삭제

1차시 30–45분 강의자 시연이다. 체크 상자의 `change`와 삭제 버튼의 `click`에서 배열을 바꾸고 `showList()`로 다시 그린다. 고칠 할 일은 화면의 줄 번호가 아니라 `id`로 찾는다. [실습 화면](index.html) · [app.js](app.js)

## 조작 순서

1. 열면 세 줄이 보이고 '실습 폴더 만들기'만 흐리다.
2. '예제 열어 보기'의 체크 상자를 켠다. 그 줄이 흐려진다. 다시 끄면 원래대로 돌아온다.
3. '실습지 읽기' 옆 **삭제**를 누른다. 그 줄만 사라진다.
4. 새 할 일을 추가한 뒤 2·3을 다시 해 본다. 새 줄도 같은 방법으로 완료·삭제된다.

새로고침하면 처음 세 줄로 돌아간다.

## 빈칸 2·3과 같은 줄

`findTodoIndex(id)`는 제공 함수다. `todos`를 처음부터 돌며 `id`가 같은 할 일의 위치를 돌려준다.

```js
checkbox.addEventListener('change', function () {
  const index = findTodoIndex(todo.id);
  todos[index].done = checkbox.checked;
  showList();
});

removeButton.addEventListener('click', function () {
  const index = findTodoIndex(todo.id);
  todos.splice(index, 1);
  showList();
});
```

[ex03](../ex03_todo_save/README.md)의 빈칸 2·3은 여기에 `saveList();` 한 줄씩을 더한다. 기말 문제은행의 `w10_list_delete`는 문자열 배열을 위치 `i`로 지운다. 이번 주처럼 객체에 `id`를 두는 방식과 구분한다.
