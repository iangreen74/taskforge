const list = document.getElementById('task-list');
const form = document.getElementById('new-task-form');
const titleInput = document.getElementById('new-task-title');

async function loadTasks() {
  const res = await fetch('/api/tasks');
  if (!res.ok) return;
  const tasks = await res.json();
  render(tasks);
}

function render(tasks) {
  list.innerHTML = '';
  for (const t of tasks) {
    const li = document.createElement('li');
    li.className = 'task' + (t.completed ? ' completed' : '');
    li.innerHTML = `
      <input type="checkbox" ${t.completed ? 'checked' : ''} data-id="${t.id}">
      <span class="title">${escape(t.title)}</span>
      <button class="delete" data-id="${t.id}">Delete</button>
    `;
    list.appendChild(li);
  }
}

function escape(s) {
  return String(s).replace(/[&<>"']/g, c => ({
    '&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'
  }[c]));
}

form.addEventListener('submit', async (e) => {
  e.preventDefault();
  const title = titleInput.value;
  const res = await fetch('/api/tasks', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({title}),
  });
  if (res.ok) {
    titleInput.value = '';
    await loadTasks();
  }
});

list.addEventListener('change', async (e) => {
  if (e.target.matches('input[type=checkbox]')) {
    const id = e.target.dataset.id;
    await fetch(`/api/tasks/${id}`, {
      method: 'PATCH',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({completed: e.target.checked}),
    });
    await loadTasks();
  }
});

list.addEventListener('click', async (e) => {
  if (e.target.matches('.delete')) {
    const id = e.target.dataset.id;
    await fetch(`/api/tasks/${id}`, {method: 'DELETE'});
    await loadTasks();
  }
});

loadTasks();
