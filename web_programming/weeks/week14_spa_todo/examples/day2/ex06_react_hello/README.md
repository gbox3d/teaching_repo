# ex06 React 첫 화면

2차시 30–40분 강의자 시연이다. React를 설치하지 않고 CDN 세 줄로 읽어, JSX로 쓴 컴포넌트 함수 하나를 `#root`에 그린다. [실습 화면](index.html)

## 파일 구성

이 폴더에는 `index.html` 하나만 둔다. `body` 끝에 다음 네 `script`를 이 순서로 둔다. `defer`는 붙이지 않는다.

| 순서 | 읽는 것 | 하는 일 |
|---|---|---|
| 1 | [React 18.3.1](https://cdnjs.cloudflare.com/ajax/libs/react/18.3.1/umd/react.development.js) | 전역 `React`(`React.useState` 등) |
| 2 | [ReactDOM 18.3.1](https://cdnjs.cloudflare.com/ajax/libs/react-dom/18.3.1/umd/react-dom.development.js) | 전역 `ReactDOM`(`ReactDOM.createRoot`) |
| 3 | [Babel 7.29.13](https://cdnjs.cloudflare.com/ajax/libs/babel-standalone/7.29.13/babel.min.js) | 문서를 다 읽은 뒤 `text/babel` 블록의 JSX를 브라우저에서 JavaScript로 바꿔 실행 |
| 4 | `<script type="text/babel">` | 컴포넌트와 `ReactDOM.createRoot(…).render(…)` |

JSX는 `.js` 파일에 두지 않는다. `node --check`가 `SyntaxError: Unexpected token '<'`로 실패하고, 사이트 빌드는 `.jsx`를 복사하지 않는다.

## 조작 순서

1. 열면 제목 아래 파란 상자에 'student01 · 할 일 3개'와 '이 상자는 React가 그렸습니다.'가 보인다. 제목은 HTML에 직접 쓴 것이고 상자는 React가 그렸다.
2. `const count = 3;`을 `5`로 바꾸고 새로고침한다. JSX의 `{count}` 자리가 '5개'로 바뀐다.
3. DevTools **Elements**에서 `#root` 안에 `<div class="w3-panel w3-pale-blue">`가 생긴 것을 본다. JSX에서는 `class` 대신 `className`을 쓴다.

## Console에 보이는 줄

정상일 때도 다음 두 줄이 보인다. 오류가 아니다.

- `Download the React DevTools for a better development experience: https://reactjs.org/link/react-devtools`(React development 빌드의 안내)
- `You are using the in-browser Babel transformer. Be sure to precompile your scripts for production - https://babeljs.io/docs/setup/`(노란 경고. 수업처럼 빌드 없이 브라우저에서 JSX를 바꿀 때 나온다)

처음 열 때 `favicon.ico`의 404 빨간 줄(`Failed to load resource: the server responded with a status of 404 (Not Found)`) 하나가 보일 수 있는데 이것도 괜찮다([서버 사용 안내](../../../../../tools/static-server/README.md#터미널에-찍히는-줄-읽기)). 이 세 줄 말고 빨간 줄이 있으면 먼저 **Network**에서 세 CDN 주소가 모두 200인지 본다. React 주소가 열리지 않으면 `Uncaught TypeError: Cannot read properties of undefined (reading '__SECRET_INTERNALS_DO_NOT_USE_OR_YOU_WILL_BE_FIRED')`와 `Uncaught TypeError: ReactDOM.createRoot is not a function`이 나오고 상자가 그려지지 않는다. 세 주소가 모두 200이면 JSX를 고친다.
