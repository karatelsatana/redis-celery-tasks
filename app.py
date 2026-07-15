from fastapi import FastAPI
from tasks import slow_task, app as celery_app
from celery.result import AsyncResult

app = FastAPI()

@app.post("/run-task")
def run_task(x: int, y: int):
    result = slow_task.delay(x, y) # type: ignore
    return {"task_id": result.id}

@app.get("/task-status/{task_id}")
def task_status(task_id: str):
    result = AsyncResult(task_id, app=celery_app)
    return {"status": result.status, "result": result.result}