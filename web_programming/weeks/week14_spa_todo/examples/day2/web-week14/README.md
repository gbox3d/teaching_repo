# web-week14 · 할 일 목록 완성본

14주 2차시가 끝났을 때의 `web-week14` 저장소 맨 위 전체다. 1차시의 추가·완료·삭제·저장에 2차시의 hash 필터와 남은 개수를 더했다. 저장 키는 `week14-todos`다. [완성 화면](index.html) · [app.js](app.js) · [React 화면](react/index.html)

```text
web-week14/
  index.html       할 일 목록 화면
  app.js           동작 전체
  react/index.html 같은 할 일 목록의 React판(ex07_react_todo/index.html과 같은 파일)
```

14주는 13주 완성본에서 시작하지 않는 새 저장소다. `app.start.js`는 2차시 실습의 시작 틀이고 학생 저장소에는 `app.js`라는 이름으로 들어간다.

## 2차시 실습 시작

1차시 저장소의 `index.html`과 `app.js`를 이 폴더의 `index.html`과 `app.start.js`(이름을 `app.js`로 바꾼다)로 바꿔 시작한다. 시작 틀에는 1차시 빈칸 1~3이 채워져 있어 1차시를 못 끝낸 학생도 같은 자리에서 시작한다. 시작 틀을 열면 어느 메뉴를 눌러도 모든 할 일이 보이고 남은 개수 자리는 비어 있다.

| 빈칸 | 자리 | 줄 수 |
|---|---|---|
| 4 | `isVisible(todo, filter)` 안 `if` 두 줄. 마지막 `return true;`는 제공 | 2줄 |
| 5 | `showList()` 끝. 남은 개수를 세어 `count`에 표시 | 5줄 |

`loadList()`·`saveList()`·`findTodoIndex(id)`·`getFilter()`·`showMenu(filter)`, 메뉴 버튼과 `hashchange` 리스너는 제공 코드다.

## 동작 확인

1. 시험 삼아 넣은 할 일을 지우고, 할 일 세 개를 추가해 하나를 완료한다. 메뉴 **전체**가 파랗고 '남은 할 일 2개'.
2. **완료**를 누른다. 주소가 `#done`이 되고 완료한 한 줄만 보인다. 이 화면이 제출 캡처다(주소창이 보이게).
3. 새로고침한다. `#done` 화면이 그대로 열린다.
4. 뒤로 가기를 누른다. 앞의 화면으로 돌아간다.
5. 주소창 끝을 `#abc`로 고친다. 전체가 보이고 메뉴는 **전체**가 파랗다.
6. **할 일** 화면에서 한 줄을 삭제한다. 그 줄만 사라지고 개수가 줄어든다.
7. 아래 **React로 만든 할 일 목록**을 누른다. 빈 React 화면이 열린다. React판은 저장하지 않아 바닐라 화면의 목록과 따로다.
