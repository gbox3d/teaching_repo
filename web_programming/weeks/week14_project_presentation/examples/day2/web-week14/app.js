const form = document.querySelector('#todo-form');
const textInput = document.querySelector('#todo-text');
const notice = document.querySelector('#notice');
const list = document.querySelector('#list');
const count = document.querySelector('#count');
const allButton = document.querySelector('#all-button');
const activeButton = document.querySelector('#active-button');
const doneButton = document.querySelector('#done-button');
const storageKey = 'week14-todos';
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

// 제공 코드: 주소의 # 뒤 값으로 보기를 고른다. 모르는 값이면 전체
function getFilter() {
  if (location.hash === '#active') return 'active';
  if (location.hash === '#done') return 'done';
  return 'all';
}

// 제공 코드: 지금 보기의 메뉴 버튼에 w3-blue
function showMenu(filter) {
  allButton.classList.remove('w3-blue');
  activeButton.classList.remove('w3-blue');
  doneButton.classList.remove('w3-blue');
  if (filter === 'all') allButton.classList.add('w3-blue');
  if (filter === 'active') activeButton.classList.add('w3-blue');
  if (filter === 'done') doneButton.classList.add('w3-blue');
}

function isVisible(todo, filter) {
  if (filter === 'active') return todo.done === false;
  if (filter === 'done') return todo.done === true;
  return true;
}

function showList() {
  const filter = getFilter();
  showMenu(filter);
  list.innerHTML = '';
  for (let i = 0; i < todos.length; i++) {
    const todo = todos[i];
    if (isVisible(todo, filter)) {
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

  let left = 0;
  for (let i = 0; i < todos.length; i++) {
    if (todos[i].done === false) left = left + 1;
  }
  count.textContent = `남은 할 일 ${left}개`;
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

allButton.addEventListener('click', function () {
  location.hash = 'all';
});
activeButton.addEventListener('click', function () {
  location.hash = 'active';
});
doneButton.addEventListener('click', function () {
  location.hash = 'done';
});
window.addEventListener('hashchange', showList);

loadList();
showList();
