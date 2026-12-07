
import sqlite3
from pathlib import Path

from fastapi import FastAPI, HTTPException, Query, Response, status

from app.schemas import Task, TaskCreate, TaskUpdate


app = FastAPI(
    title="Task Manager API",
    description="A REST API to manage daily tasks",
    version="1.0.0"
)

DB_PATH = Path("tasks.db")


def connect_db():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def create_table():
    with connect_db() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT NOT NULL DEFAULT '',
                completed BOOLEAN NOT NULL DEFAULT 0
            )
        """)


def row_to_task(row):
    return Task(
        id=row["id"],
        title=row["title"],
        description=row["description"],
        completed=bool(row["completed"])
    )


@app.on_event("startup")
def startup_event():
    create_table()


@app.get("/")
def home():
    return {"message": "Welcome to Task Manager API"}


@app.post("/tasks", response_model=Task, status_code=status.HTTP_201_CREATED)
def create_task(task: TaskCreate):
    with connect_db() as connection:
        cursor = connection.execute(
            """
            INSERT INTO tasks (title, description, completed)
            VALUES (?, ?, ?)
            """,
            (task.title, task.description, task.completed)
        )
        task_id = cursor.lastrowid

        row = connection.execute(
            "SELECT * FROM tasks WHERE id = ?", (task_id,)
        ).fetchone()

    return row_to_task(row)


@app.get("/tasks", response_model=list[Task])
def get_tasks(completed: bool | None = Query(default=None)):
    with connect_db() as connection:
        if completed is None:
            rows = connection.execute(
                "SELECT * FROM tasks ORDER BY id"
            ).fetchall()
        else:
            rows = connection.execute(
                "SELECT * FROM tasks WHERE completed = ? ORDER BY id",
                (completed,)
            ).fetchall()

    return [row_to_task(row) for row in rows]


@app.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id: int):
    with connect_db() as connection:
        row = connection.execute(
            "SELECT * FROM tasks WHERE id = ?", (task_id,)
        ).fetchone()

    if row is None:
        raise HTTPException(status_code=404, detail="Task not found")

    return row_to_task(row)


@app.put("/tasks/{task_id}", response_model=Task)
def replace_task(task_id: int, task: TaskCreate):
    with connect_db() as connection:
        cursor = connection.execute(
            """
            UPDATE tasks
            SET title = ?, description = ?, completed = ?
            WHERE id = ?
            """,
            (task.title, task.description, task.completed, task_id)
        )

        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Task not found")

        row = connection.execute(
            "SELECT * FROM tasks WHERE id = ?", (task_id,)
        ).fetchone()

    return row_to_task(row)


@app.patch("/tasks/{task_id}", response_model=Task)
def update_task(task_id: int, task: TaskUpdate):
    updates = task.model_dump(exclude_unset=True)

    if not updates:
        raise HTTPException(status_code=400, detail="No update data provided")

    allowed_fields = {"title", "description", "completed"}

    if not set(updates).issubset(allowed_fields):
        raise HTTPException(status_code=400, detail="Invalid update fields")

    with connect_db() as connection:
        row = connection.execute(
            "SELECT * FROM tasks WHERE id = ?", (task_id,)
        ).fetchone()

        if row is None:
            raise HTTPException(status_code=404, detail="Task not found")

        for field, value in updates.items():
            if value is not None:
                connection.execute(
                    f"UPDATE tasks SET {field} = ? WHERE id = ?",
                    (value, task_id)
                )

        updated_row = connection.execute(
            "SELECT * FROM tasks WHERE id = ?", (task_id,)
        ).fetchone()

    return row_to_task(updated_row)


@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int):
    with connect_db() as connection:
        cursor = connection.execute(
            "DELETE FROM tasks WHERE id = ?", (task_id,)
        )

    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Task not found")

    return Response(status_code=status.HTTP_204_NO_CONTENT)
