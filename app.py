from fastapi import FastAPI, UploadFile
import shutil
from tasks import slow_task, app as celery_app
from tasks import process_csv
from celery.result import AsyncResult # # type: ignore
import os

os.makedirs("uploads", exist_ok=True)

app = FastAPI()

@app.post("/run-task")
def run_task(x: int, y: int):
    result = slow_task.delay(x, y) # type: ignore
    return {"task_id": result.id}

@app.get("/task-status/{task_id}")
def task_status(task_id: str):
    result = AsyncResult(task_id, app=celery_app)
    return {"status": result.status, "result": result.result}

@app.post("/upload-csv")
def upload_csv(file: UploadFile):
    file_path = f"uploads/{file.filename}"
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    result = process_csv.delay(file_path) # type: ignore
    return {"task_id": result.id}