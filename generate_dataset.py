generate_dataset.py

from faker import Faker
import pandas as pd
import random

fake = Faker()

products = [
    "Laptop",
    "Mouse",
    "Keyboard",
    "Monitor",
    "Printer",
    "Headphones",
    "Camera",
    "Tablet"
]

cities = [
    "Delhi",
    "Mumbai",
    "Kolkata",
    "Bangalore",
    "Hyderabad",
    "Chennai"
]

rows = []

for i in range(1000):

    rows.append({

        "CustomerID": i + 1,

        "Name": fake.name(),

        "Age": random.randint(18,65),

        "City": random.choice(cities),

        "Product": random.choice(products),

        "Quantity": random.randint(1,5),

        "Price": random.randint(1000,80000)

    })

df = pd.DataFrame(rows)

df["TotalAmount"] = df["Quantity"] * df["Price"]

df.to_csv("data/raw/customer_logs.csv", index=False)

print(df.head())
