from datetime import date, datetime, timezone
from enum import Enum
from typing import Optional
from uuid import uuid4

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI(title="LifeOS API", version="0.1.0", description="Personal operations API for tasks, commitments and currency preferences.")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

class Priority(str, Enum):
    low = "low"
    medium = "medium"
    high = "high"

class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=180)
    due_date: Optional[date] = None
    priority: Priority = Priority.medium

class Task(TaskCreate):
    id: str
    completed: bool = False
    created_at: datetime

class TaskUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=1, max_length=180)
    due_date: Optional[date] = None
    priority: Optional[Priority] = None
    completed: Optional[bool] = None

class CurrencyPreference(BaseModel):
    currency: str = Field(pattern=r"^[A-Z]{3}$")
    locale: str = Field(default="en-IN", min_length=2, max_length=20)

# In-memory starter repository. Replace with PostgreSQL before production use.
_tasks: dict[str, Task] = {}

@app.get("/health")
def health():
    return {"status": "ok", "service": "lifeos-api", "timestamp": datetime.now(timezone.utc).isoformat()}

@app.get("/api/v1/tasks", response_model=list[Task])
def list_tasks():
    return sorted(_tasks.values(), key=lambda task: (task.due_date or date.max, task.created_at))

@app.post("/api/v1/tasks", response_model=Task, status_code=201)
def create_task(payload: TaskCreate):
    title = payload.title.strip()
    if not title:
        raise HTTPException(status_code=422, detail="Task title cannot contain only whitespace")
    task = Task(id=str(uuid4()), title=title, due_date=payload.due_date, priority=payload.priority, created_at=datetime.now(timezone.utc))
    _tasks[task.id] = task
    return task

@app.patch("/api/v1/tasks/{task_id}", response_model=Task)
def update_task(task_id: str, payload: TaskUpdate):
    task = _tasks.get(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    changes = payload.model_dump(exclude_unset=True)
    if "title" in changes and changes["title"] is not None:
        changes["title"] = changes["title"].strip()
        if not changes["title"]:
            raise HTTPException(status_code=422, detail="Task title cannot contain only whitespace")
    updated = task.model_copy(update=changes)
    _tasks[task_id] = updated
    return updated

@app.delete("/api/v1/tasks/{task_id}", status_code=204)
def delete_task(task_id: str):
    if _tasks.pop(task_id, None) is None:
        raise HTTPException(status_code=404, detail="Task not found")

@app.put("/api/v1/preferences/currency")
def save_currency(payload: CurrencyPreference):
    return {"currency": payload.currency, "locale": payload.locale, "saved": True}
