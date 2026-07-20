from celery import Celery # type: ignore
import time
import csv

app = Celery('tasks', broker='redis://localhost:6379/0', backend='redis://localhost:6379/1')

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