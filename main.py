import json
import uuid
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

DB_FILE = "tasks.json"

def load_tasks():
    try:
        with open(DB_FILE,"r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []

def save_tasks(tasks):
    with open(DB_FILE,"w") as f:
        json.dump(tasks, f, indent=4)


class Task(BaseModel):
    title:str
    description:str
    status:str = "pending"


@app.get("/")
def read_all_task():
    tasks = load_tasks()
    return {"tasks":tasks}

@app.get("/tasks/{task_id}")
def read_task(task_id:int):
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            return {"message":"Task found successfully","task":task}
    return {"error":"Task not found"}

@app.post("/tasks/{task_id}")
def create_task(task: Task):
    tasks = load_tasks()
    task = {
        "id": str(uuid.uuid4()),
        "title": task.title,
        "description": task.description,
        "status": task.status
    }
    tasks.append(task)
    save_tasks(tasks)
    return {"message":"Task Created successfully","task":task}

@app.put("/tasks/{task_id}")
def update_task(task_id: int, task: Task):
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["title"] = task.title
            task["description"] = task.description
            task["status"] = task.status
            save_tasks(tasks)
            return {"message":"Task updated successfully","task":task}
    return {"error": "Task not found"}

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            save_tasks(tasks)
            return {"message":"Task deleted successfully"}
    return {"error":"Task not found"}