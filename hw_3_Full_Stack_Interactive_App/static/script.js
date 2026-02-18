document.addEventListener('DOMContentLoaded', () => {
    loadTodos();

    const form = document.getElementById('todo-form');
    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        const taskInput = document.getElementById('task-input');
        const categoryInput = document.getElementById('category-input');

        const response = await fetch('/api/add', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({
                task: taskInput.value,
                category: categoryInput.value
            })
        });

        if (response.ok) {
            taskInput.value = ''; // Clear input
            loadTodos(); // Refresh list instantly
        }
    });
});

async function loadTodos() {
    const response = await fetch('/api/todos');
    const todos = await response.json();
    const list = document.getElementById('todo-list');
    list.innerHTML = '';

    todos.forEach(todo => {
        const item = document.createElement('div');
        item.className = 'todo-item';
        item.innerHTML = `
            <div>
                <strong>${todo.category}</strong>
                <p>${todo.task}</p>
            </div>
            <button class="delete-btn" onclick="confirmDelete(${todo.id})">Delete</button>
        `;
        list.appendChild(item);
    });
}

function confirmDelete(id) {
    if (confirm('Are you sure?')) {
        fetch(`/api/delete/${id}`, { method: 'DELETE' })
            .then(() => loadTodos());
    }
}