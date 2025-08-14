const signupForm = document.getElementById("signup-form");
const taskForm = document.getElementById("task-form");
const taskList = document.getElementById("task-list");

signupForm.addEventListener("submit", async (e) => {
  e.preventDefault();
  const username = document.getElementById("username").value;
  const password = document.getElementById("password").value;

  const res = await fetch("http://localhost:5000/signup", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ username, password })
  });

  const data = await res.json();
  alert(data.message);
});

const loadTasks = async () => {
  const res = await fetch("http://localhost:5000/tasks");
  const tasks = await res.json();
  taskList.innerHTML = "";
  tasks.forEach(task => {
    const div = document.createElement("div");
    div.className = "task";
    div.innerHTML = `<strong>${task.title}</strong><p>${task.description}</p><small>Assigned to: ${task.assigned_to}</small>`;
    taskList.appendChild(div);
  });
};

loadTasks();

taskForm.addEventListener("submit", async (e) => {
  e.preventDefault();
  const title = document.getElementById("title").value;
  const description = document.getElementById("description").value;
  const assigned_to = document.getElementById("assigned_to").value;

  const res = await fetch("http://localhost:5000/tasks", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ title, description, assigned_to })
  });

  await loadTasks();
});