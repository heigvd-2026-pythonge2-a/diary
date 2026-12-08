"""
Mini API de gestion de tâches (démo FastAPI)
Lancer :  pip install "fastapi[standard]"   puis   fastapi dev main.py
Doc interactive : http://127.0.0.1:8000/docs
"""
from datetime import datetime
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field

app = FastAPI(title="Todo API", version="1.0")


class TaskIn(BaseModel):
    title: str = Field(min_length=1, max_length=100, examples=["Réviser FastAPI"])
    priority: int = Field(default=1, ge=1, le=5, description="1 = basse, 5 = urgente")


class Task(TaskIn):
    id: int
    done: bool = False
    created_at: datetime


tasks: dict[int, Task] = {}   # "base de données" en mémoire
next_id = 1


@app.get("/")
def root():
    return {"message": "Bienvenue sur la Todo API", "nb_taches": len(tasks)}


@app.post("/tasks", response_model=Task, status_code=201)
def create_task(data: TaskIn):
    global next_id
    task = Task(id=next_id, created_at=datetime.now(), **data.model_dump())
    tasks[next_id] = task
    next_id += 1
    return task


@app.get("/tasks", response_model=list[Task])
def list_tasks(done: bool | None = None, min_priority: int = Query(1, ge=1, le=5)):
    result = [t for t in tasks.values() if t.priority >= min_priority]
    if done is not None:
        result = [t for t in result if t.done == done]
    return sorted(result, key=lambda t: t.priority, reverse=True)


@app.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id: int):
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Tâche introuvable")
    return tasks[task_id]


@app.patch("/tasks/{task_id}/done", response_model=Task)
def mark_done(task_id: int):
    task = get_task(task_id)
    task.done = True
    return task


@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: int):
    get_task(task_id)
    del tasks[task_id]