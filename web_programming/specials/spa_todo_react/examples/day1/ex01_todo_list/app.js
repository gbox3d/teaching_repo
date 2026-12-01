const form = document.querySelector('#todo-form');
const textInput = document.querySelector('#todo-text');
const notice = document.querySelector('#notice');
const list = document.querySelector('#list');
let todos = [
  { id: 1, text: '실습 폴더 만들기', done: true },
  { id: 2, text: '예제 열어 보기', done: false }
];

function showList() {
  list.innerHTML = '';
  for (let i = 0; i < todos.length; i++) {
    const todo = todos[i];
    const li = document.createElement('li');
    const label = document.createElement('label');
    const checkbox = document.createElement('input');
    checkbox.type = 'checkbox';
    checkbox.className = 'w3-check';
    checkbox.checked = todo.done;
    li.append(label);

    label.append(checkbox);
    label.append(' ' + todo.text);
    if (todo.done) li.classList.add('w3-opacity');
    list.append(li);
  }
}

form.addEventListener('submit', function (event) {
  event.preventDefault();
  const text = textInput.value.trim();
  if (text === '') {
    notice.textContent = '할 일을 입력하세요.';
    textInput.focus();
    return;
  }
  notice.textContent = '';
  todos.push({ id: Date.now(), text: text, done: false });
  showList();
  form.reset();
  textInput.focus();
});

showList();
