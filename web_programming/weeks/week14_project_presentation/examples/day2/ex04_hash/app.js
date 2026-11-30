const allButton = document.querySelector('#all-button');
const activeButton = document.querySelector('#active-button');
const doneButton = document.querySelector('#done-button');
const hashText = document.querySelector('#hash-text');
const changeCount = document.querySelector('#change-count');
let changes = 0;

function showHash() {
  if (location.hash === '') {
    hashText.textContent = '빈 문자열';
  } else {
    hashText.textContent = location.hash;
  }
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

window.addEventListener('hashchange', function () {
  changes = changes + 1;
  changeCount.textContent = `hashchange ${changes}회`;
  showHash();
});

showHash();
