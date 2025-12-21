import { useState, useEffect } from "react";
import Navbar from "./Navbar";
import "../styles/Todo.css";

const Todo = () => {
  const [todoList, setTodoList] = useState([]);
  const [activeItem, setActiveItem] = useState({
    id: null,
    title: "",
    completed: false,
  });
  const [editing, setEditing] = useState(false);

  useEffect(() => {
    fetchTasks();
  }, []);

  function fetchTasks() {
    const token = localStorage.getItem("access");

    fetch("http://127.0.0.1:8000/api/task-list/", {
      headers: {
        Authorization: `Bearer ${token}`,
      },
    })
      .then((res) => res.json())
      .then((data) => setTodoList(data))
      .catch((err) => console.error(err));
  }

  function handleChange(e) {
    setActiveItem({ ...activeItem, title: e.target.value });
  }

  function handleSubmit(e) {
    e.preventDefault();
    const token = localStorage.getItem("access");

    let url = "http://127.0.0.1:8000/api/task-create/";
    if (editing) {
      url = `http://127.0.0.1:8000/api/task-update/${activeItem.id}/`;
      setEditing(false);
    }

    fetch(url, {
      method: "POST",
      headers: {
        Authorization: `Bearer ${token}`,
        "Content-Type": "application/json",
      },
      body: JSON.stringify(activeItem),
    }).then(() => {
      fetchTasks();
      setActiveItem({ id: null, title: "", completed: false });
    });
  }

  function startEdit(task) {
    setActiveItem(task);
    setEditing(true);
  }

  function deleteItem(task) {
    const token = localStorage.getItem("access");

    fetch(`http://127.0.0.1:8000/api/task-delete/${task.id}/`, {
      method: "DELETE",
      headers: {
        Authorization: `Bearer ${token}`,
      },
    }).then(() => fetchTasks());
  }

  function strikeUnstrike(task) {
    const token = localStorage.getItem("access");

    fetch(`http://127.0.0.1:8000/api/task-update/${task.id}/`, {
      method: "POST",
      headers: {
        Authorization: `Bearer ${token}`,
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        title: task.title,
        completed: !task.completed,
      }),
    }).then(() => fetchTasks());
  }

  return (
    <div className="container">
      <div id="task-container">
        <Navbar />

        <form onSubmit={handleSubmit} id="form">
          <div className="flex-wrapper">
            <input
              className="form-control"
              value={activeItem.title}
              onChange={handleChange}
              placeholder="Add task..."
            />
            <input id="submit" type="submit" value="Add" />
          </div>
        </form>

        <div id="list-wrapper">
          {todoList.map((task) => (
            <div key={task.id} className="task-wrapper">
              <div onClick={() => strikeUnstrike(task)}>
                {task.completed ? <strike>{task.title}</strike> : task.title}
              </div>

              <button onClick={() => startEdit(task)}>Edit</button>
              <button onClick={() => deleteItem(task)}>-</button>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};

export default Todo;
