from celery import Celery # type: ignore
import time

app = Celery('tasks', broker='redis://localhost:6379/0', backend='redis://localhost:6379/1')

@app.task
def slow_task(x, y):
    time.sleep(5)
    return x + y