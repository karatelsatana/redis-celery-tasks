from celery import Celery # type: ignore
import time
import csv
import os

REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")
REDIS_BACKEND_URL = os.getenv("REDIS_BACKEND_URL", "redis://localhost:6379/1")

app = Celery('tasks', broker=REDIS_URL, backend=REDIS_BACKEND_URL)

@app.task
def slow_task(x, y):
    time.sleep(5)
    return x + y

@app.task
def process_csv(sales_data):
    total_price = 0
    row_count = 0

    with open(sales_data, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            total_price += float(row["price"])
            row_count += 1

    return {"rows": row_count, "total_price": round(total_price, 2)}