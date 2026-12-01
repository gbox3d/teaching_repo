const form = document.querySelector('#todo-form');
const textInput = document.querySelector('#todo-text');
const notice = document.querySelector('#notice');
const list = document.querySelector('#list');
let todos = [
  { id: 1, text: '실습 폴더 만들기', done: true },
  { id: 2, text: '예제 열어 보기', done: false },
  { id: 3, text: '실습지 읽기', done: false }
];

// 제공 코드: id가 같은 할 일의 배열 위치. 없으면 -1
function findTodoIndex(id) {
  for (let i = 0; i < todos.length; i++) {
    if (todos[i].id === id) {
      return i;
    }
  }
  return -1;
}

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
    const removeButton = document.createElement('button');
    removeButton.type = 'button';
    removeButton.className = 'w3-button w3-small w3-right';
    removeButton.textContent = '삭제';
    li.append(label);
    li.append(removeButton);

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
