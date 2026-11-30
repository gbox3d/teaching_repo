---
marp: true
theme: default
paginate: true
header: "Web programming · Week 14"
footer: "SPA · hash · React"
---

# SPA Techniques with a Todo App and a First Look at React

| Session | What you build | New in this session |
|---|---|---|
| Session 1 | A to-do list that keeps additions, completions and deletions after a reload | To-do object (`id`, `text`, `done`), `Date.now()`, checkbox and `change` |
| Session 2 | All, active and done views chosen by the part of the address after `#`, and the same list in React | `location.hash`, `hashchange`, React components and `React.useState` |

No server and no `fetch` this week. Each session is a 60-minute lecture and demo followed by a 30-minute lab. The result is one screenshot of the `#done` view.

[Example index](examples/README.md) · [Lab sheet](lab.md)

---

## Session 1 · 0–5 min · Setup

Open the new repository `web-week14` and start the static server. Week 14 does not continue from the Week 13 final version.

```powershell
node server.mjs
```

You are ready when `http://localhost:8000/` opens. One 404 line for `favicon.ico` in the Console is fine.

---

## Session 1 · 5–15 min · Page loads and redrawing

| | Week 13 guestbook | This week's to-do list |
|---|---|---|
| When you click a menu or button | The browser fetches the HTML again (Document in Network) | The HTML stays; only the list is redrawn |
| What the screen shows | Entries saved on the server | The browser array `todos` |

An app that changes its screen inside one HTML page is a single-page application (SPA).

[ex01 Drawing the to-do list](examples/day1/ex01_todo_list/index.html)

---

## Session 1 · 15–30 min · To-do objects and `showList()`

```js
todos.push({ id: Date.now(), text: text, done: false });
showList();
```

`showList()` empties the list and draws the array from the start. Blank 1 is at the end of the `for` loop.

```js
label.append(checkbox);
label.append(' ' + todo.text);
if (todo.done) li.classList.add('w3-opacity');
list.append(li);
```

The `id` is a name tag on each to-do. It plays the same role as the entry ID in the Week 13 guestbook and the React `key` in Session 2.

---

## Session 1 · 30–45 min · Mark done and delete by `id`

```js
checkbox.addEventListener('change', function () {
  const index = findTodoIndex(todo.id);
  todos[index].done = checkbox.checked;   // blank 2
  saveList();
  showList();
});
```

Delete (blank 3) also gets the position with `findTodoIndex(todo.id)`, calls `todos.splice(index, 1)`, then saves and redraws. `findTodoIndex(id)` is provided. The final exam item `w10_list_delete` deletes from a string array by position `i`.

[ex02 Done and delete](examples/day1/ex02_todo_done/index.html)

---

## Session 1 · 45–55 min · Save and restore

| Function | When it runs | What it does |
|---|---|---|
| `loadList()` | Once when the page opens | Reads `week14-ex03-todos` into `todos`. A broken value gives an empty list |
| `saveList()` | Every time the array changes | Saves `JSON.stringify(todos)` |

The names and structure match the Week 11 guestbook. Students call `saveList();` inside blanks 2 and 3.

[ex03 To-do list with saving](examples/day1/ex03_todo_save/index.html)

---

## Session 1 · 55–60 min · Lab instructions

Copy `index.html` and `app.start.js` from `ex03_todo_save` into `web-week14` and rename `app.start.js` to `app.js`.

| Lab 30 min | Blank | Check |
|---|---|---|
| 0–10 min | 1 · 4 lines in the `for` loop of `showList()` | A new to-do appears at the end of the list |
| 10–17 min | 2 · 3 lines in the `change` listener | A done item fades and stays faded after a reload |
| 17–24 min | 3 · 4 lines in the delete listener | Only the clicked row disappears |
| 24–30 min | Check | Delete test to-dos, then add three → mark one done → delete another → reload |

[Lab page](https://github.com/gbox3d/teaching_repo/tree/main/web_programming/weeks/week14_project_presentation) · [Lab sheet](lab.md)

---

## Session 2 · 0–5 min · Setup

Replace `index.html` and `app.js` in `web-week14` with `index.html` and `app.start.js` (renamed to `app.js`) from `day2/web-week14/`. The Session 1 blanks are already filled.

Students who did not finish Session 1 start from the same files. The storage key differs, so to-dos from Session 1 do not appear. Three menu buttons appear, and for now every to-do shows under every menu.

---

## Session 2 · 5–15 min · `location.hash` and `hashchange`

```js
activeButton.addEventListener('click', function () {
  location.hash = 'active';        // the address now ends with #active
});
window.addEventListener('hashchange', showList);
```

When only the part after `#` changes, the page is not fetched again. Typing `#done` in the address bar or pressing Back fires the same `hashchange`.

[ex04 The hash in the address](examples/day2/ex04_hash/index.html)

---

## Session 2 · 15–30 min · Filtered views and the remaining count

| Address | `getFilter()` | Rows shown |
|---|---|---|
| `#all`, `#abc`, none | `'all'` | All |
| `#active` | `'active'` | Rows that are not faded |
| `#done` | `'done'` | Faded rows |

Blank 4 is the two `if` lines in `isVisible(todo, filter)`. Blank 5 is five lines at the end of `showList()` that count unfinished to-dos. Count the whole array, not the rows on screen. The provided function `showMenu(filter)` adds `w3-blue` to the current menu.

[ex05 To-do filter](examples/day2/ex05_todo_filter/index.html) · [Final version](examples/day2/web-week14/index.html)

---

## Session 2 · 30–40 min · A first React screen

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

This is a shortened version of ex06. A JSX `{value}` slot shows the value of a variable. The React DevTools notice and the Babel warning in the Console are not errors.

[ex06 A first React screen](examples/day2/ex06_react_hello/index.html)

---

## Session 2 · 40–50 min · The same list in React

```js
const todosState = React.useState([]);
const todos = todosState[0];
const setTodos = todosState[1];
```

| Plain JavaScript | React |
|---|---|
| Change the array, then call `showList()` | Build a new array and pass it to `setTodos(next)`; React redraws |
| Build rows with `createElement` | `TodoItem` receives one to-do through props and returns JSX. Each row has `key={todos[i].id}` |

If you `splice` the same array or change `todos[i].done` directly and pass that array, React does not redraw. Blank 6 is four lines for the remaining count and one `<p>` line.

[ex07 To-do list in React](examples/day2/ex07_react_todo/index.html)

---

## Session 2 · 50–55 min · Compare with the React docs

The React docs and search results use the shape below. It relies on syntax outside this course (destructuring, `map`, arrow functions, spread, shorthand properties), so only read it here.

```js
const [todos, setTodos] = useState([]);
const items = todos.map((todo) => <TodoItem key={todo.id} todo={todo} />);
setTodos([...todos, { id: Date.now(), text, done: false }]);
```

The next step is a build tool such as Vite that converts JSX ahead of time. This class does not install one.

---

## Session 2 · 55–60 min · Lab instructions

| Lab 30 min | Task | Check |
|---|---|---|
| 0–8 min | Blank 4 · two `if` lines in `isVisible` | Only the right rows under `#active` and `#done` |
| 8–15 min | Blank 5 · five lines for the remaining count | The same “남은 할 일 N개” (N to-dos left) on every view |
| 15–22 min | Delete test to-dos, add three and mark one done; type `#done`, Back, reload, `#abc` · capture | The `#done` view, “남은 할 일 2개”, the address bar |
| 22–30 min | Blank 6 · `react/index.html` | “남은 할 일 N개” on the React screen |

[Lab page](https://github.com/gbox3d/teaching_repo/tree/main/web_programming/weeks/week14_project_presentation) · [Lab sheet](lab.md) · [Walkthrough](walkthrough.md)

---

# Summary and next class

- Session 1: change the state (array) and redraw, find by `id`, save and restore
- Session 2: choose a view from the hash in the address, state and components in React

This week's to-do app, hash routing and React are not in the final problem bank. The bank's `w14_rest_edit` (one PATCH or DELETE request) covers Week 13 Day 2 and stays in the final exam scope.

Week 15 is the individual final exam. [Optional final exam practice](lab.md#기말-대비-선택-연습)
