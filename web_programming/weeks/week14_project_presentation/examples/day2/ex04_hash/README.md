# ex04 주소의 hash

2차시 5–15분 강의자 시연이다. 버튼이 주소의 `#` 뒤(`location.hash`)를 바꾸고, 바뀔 때마다 `hashchange` 이벤트가 온다. 페이지는 다시 받지 않는다. [실습 화면](index.html) · [app.js](app.js)

## 조작 순서

1. 열면 `location.hash`는 '빈 문자열', 'hashchange 0회'다.
2. **할 일**을 누른다. 주소 끝이 `#active`로 바뀌고 'hashchange 1회'가 된다.
3. **완료**를 누른다. `#done`, 2회. 같은 버튼을 다시 누르면 주소가 그대로라 횟수도 그대로다.
4. 브라우저의 뒤로 가기를 누른다. `#active`로 돌아가고 횟수가 1 늘어난다.
5. 주소창 끝을 직접 `#done`으로 고치고 Enter를 누른다. 같은 함수가 돌아 횟수가 늘어난다.
6. DevTools **Network**에서 2~5 동안 문서(Document) 요청이 새로 생기지 않는 것을 본다. 13주 방명록의 메뉴는 누를 때마다 HTML을 다시 받는다.

새로고침하면 횟수는 0으로 돌아가고 주소의 hash는 남는다.

## 사용한 브라우저 API

```js
location.hash = 'active';                          // 주소 끝이 #active가 된다
window.addEventListener('hashchange', function () { // 주소의 # 뒤가 바뀔 때마다
  showHash();
});
```

메뉴는 정적 링크(`href="#…"`)가 아닌 `<button type="button">`으로 만들고, 클릭 리스너에서 `location.hash`에 값을 넣는다.
