import csv
import random

products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Headphones"]

with open("sales_data.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["id", "product", "price", "quantity"])
    for i in range(1, 5001):
        writer.writerow([
            i,
            random.choice(products),
            round(random.uniform(10, 1000), 2),
            random.randint(1, 20)
        ])

print("Готово: sales_data.csv создан, 5000 строк")