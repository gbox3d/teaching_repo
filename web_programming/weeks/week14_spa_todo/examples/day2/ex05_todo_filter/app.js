const list = document.querySelector('#list');
const count = document.querySelector('#count');
const allButton = document.querySelector('#all-button');
const activeButton = document.querySelector('#active-button');
const doneButton = document.querySelector('#done-button');
let todos = [
  { id: 1, text: '실습 폴더 만들기', done: true },
  { id: 2, text: '예제 열어 보기', done: false },
  { id: 3, text: '실습지 읽기', done: true },
  { id: 4, text: '캡처 남기기', done: false }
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
      li.append(label);

      checkbox.addEventListener('change', function () {
        const index = findTodoIndex(todo.id);
        todos[index].done = checkbox.checked;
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

showList();
