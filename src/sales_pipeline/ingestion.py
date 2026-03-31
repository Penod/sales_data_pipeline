"""Generate messy sales CSV data for pipeline practice."""
from __future__ import annotations

import csv
import random
from datetime import datetime, timedelta

from faker import Faker

from sales_pipeline.config import DATA_DIR, PROJECT_ROOT, RAW_SALES_CSV


fake = Faker()
random.seed(42)

PRODUCTS = {
    "Electronics": ["Laptop", "Phone", "Tablet", "Headphones", "Monitor"],
    "Clothing": ["T-Shirt", "Jeans", "Jacket", "Sneakers", "Hat"],
    "Food": ["Coffee", "Tea", "Chocolate", "Nuts", "Juice"],
}
REGIONS = ["North", "South", "East", "West", "Central"]
STATUSES = [
    "completed",
    "COMPLETED",
    "Completed",
    "complet ed",
    "pending",
    "PENDING",
    "Pending",
    "cancelled",
    "CANCELLED",
    None,
    "",
]


def messy_price(price: float) -> str:
    """Return price in various dirty formats."""
    choice = random.randint(0, 4)
    if choice == 0:
        return f"${price:.2f}"
    if choice == 1:
        return f"{price:.2f}".replace(".", ",")
    if choice == 2:
        return str(int(price))
    if choice == 3:
        return ""
    return str(price)


def messy_quantity(quantity: int) -> str:
    """Return quantity with inconsistent formatting."""
    words = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five"}
    choice = random.randint(0, 4)
    if choice == 0:
        return words.get(quantity, str(quantity))
    if choice == 1:
        return f"{quantity}.0"
    if choice == 2:
        return ""
    if choice == 3:
        return str(-quantity)
    return str(quantity)


def messy_date(dt: datetime) -> str:
    """Return dates in one of several messy formats."""
    formats = [
        "%Y-%m-%d",
        "%d/%m/%Y",
        "%m-%d-%Y",
        "%Y/%m/%d",
        "%b %d %Y",
        "%d %B %Y",
        "%Y%m%d",
    ]
    choice = random.randint(0, len(formats))
    if choice == len(formats):
        return ""
    return dt.strftime(random.choice(formats))


def messy_email(email: str) -> str:
    """Return email with realistic formatting mistakes."""
    choice = random.randint(0, 4)
    if choice == 0:
        return email.upper()
    if choice == 1:
        return email.replace("@", " @ ")
    if choice == 2:
        return ""
    return email


def generate_row(order_num: int) -> dict[str, str | None]:
    """Build one intentionally messy sales row."""
    category = random.choice(list(PRODUCTS))
    product = random.choice(PRODUCTS[category])
    quantity = random.randint(1, 10)
    price = round(random.uniform(5, 500), 2)
    total = round(quantity * price, 2)
    order_date = datetime.now() - timedelta(days=random.randint(0, 730))

    duplicate = random.random() <= 0.05
    order_id = (
        f"ORD-{random.randint(1, order_num):05d}"
        if duplicate
        else f"ORD-{order_num:05d}"
    )

    return {
        "order_id": order_id,
        "customer": random.choice([fake.name(), fake.name().upper(), fake.name().lower(), ""]),
        "email": messy_email(fake.email()),
        "product": random.choice([product, product.lower(), product.upper(), f" {product} "]),
        "category": random.choice([category, category.lower(), None, ""]),
        "quantity": messy_quantity(quantity),
        "unit_price": messy_price(price),
        "total": random.choice([messy_price(total), ""]),
        "order_date": messy_date(order_date),
        "region": random.choice(REGIONS + [None, ""]),
        "status": random.choice(STATUSES),
    }


def generate_sales_csv(row_count: int = 1000) -> None:
    """Generate the raw sales CSV used by the rest of the pipeline."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    rows = [generate_row(i) for i in range(1, row_count + 1)]

    with RAW_SALES_CSV.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    relative_path = RAW_SALES_CSV.relative_to(PROJECT_ROOT)
    print(f"Generated {len(rows)} rows -> {relative_path}")

