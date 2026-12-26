from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(
    title="Docker Demo Task API",
    description="A small FastAPI backend packaged and run inside Docker.",
    version="1.0.0",
)

class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    completed: bool = False

class Task(TaskCreate):
    id: int

# In-memory data is used to keep this Docker demonstration simple.
tasks: dict[int, Task] = {
    1: Task(id=1, title="Learn Docker basics", completed=False),
    2: Task(id=2, title="Build a FastAPI image", completed=True),
}
next_id = 3

@app.get("/")
def root():
    return {"message": "Docker Demo Task API is running"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/tasks", response_model=list[Task])
def get_tasks():
    return list(tasks.values())

@app.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id: int):
    task = tasks.get(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@app.post("/tasks", response_model=Task, status_code=201)
def create_task(payload: TaskCreate):
    global next_id
    task = Task(id=next_id, **payload.model_dump())
    tasks[next_id] = task
    next_id += 1
    return task

@app.put("/tasks/{task_id}", response_model=Task)
def update_task(task_id: int, payload: TaskCreate):
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    task = Task(id=task_id, **payload.model_dump())
    tasks[task_id] = task
    return task

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    del tasks[task_id]
    return {"message": f"Task {task_id} deleted"}
