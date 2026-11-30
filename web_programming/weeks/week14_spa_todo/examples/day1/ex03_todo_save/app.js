const form = document.querySelector('#todo-form');
const textInput = document.querySelector('#todo-text');
const notice = document.querySelector('#notice');
const list = document.querySelector('#list');
const storageKey = 'week14-ex03-todos';
let todos = [];

// 제공 코드: 저장 값이 손상되어도 빈 목록으로 연다.
function loadList() {
  try {
    const saved = localStorage.getItem(storageKey);
    if (saved === null) return;
    const restored = JSON.parse(saved);
    if (!Array.isArray(restored)) throw new Error('배열 형식 오류');
    for (let i = 0; i < restored.length; i++) {
      const todo = restored[i];
      if (todo === null || typeof todo.id !== 'number' || typeof todo.text !== 'string' || typeof todo.done !== 'boolean') {
        throw new Error('필드 형식 오류');
      }
    }
    todos = restored;
  } catch {
    notice.textContent = '저장 값을 불러올 수 없습니다. 할 일을 추가하면 새 목록으로 저장합니다.';
  }
}

// 제공 코드
function saveList() {
  try {
    localStorage.setItem(storageKey, JSON.stringify(todos));
    notice.textContent = '';
  } catch {
    notice.textContent = '저장하지 못했습니다. 브라우저 저장 권한이나 여유 공간을 확인하세요.';
  }
}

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
      saveList();
      showList();
    });

    removeButton.addEventListener('click', function () {
      const index = findTodoIndex(todo.id);
      todos.splice(index, 1);
      saveList();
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
  todos.push({ id: Date.now(), text: text, done: false });
  saveList();
  showList();
  form.reset();
  textInput.focus();
});

loadList();
showList();
