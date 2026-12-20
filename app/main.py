from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="TaskBoard API")

tasks: dict[int, dict] = {}
counter = 0


class TaskIn(BaseModel):
    title: str


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/tasks", status_code=201)
def create_task(task: TaskIn):
    global counter
    counter += 1
    tasks[counter] = {"id": counter, "title": task.title, "done": False}
    return tasks[counter]


@app.get("/tasks")
def list_tasks():
    return list(tasks.values())


@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    return tasks[task_id]