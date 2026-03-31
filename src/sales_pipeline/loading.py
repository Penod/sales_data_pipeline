"""Load raw CSV data into PostgreSQL."""
from __future__ import annotations

import csv
from pathlib import Path

import psycopg2

from sales_pipeline.config import DB_CONFIG, RAW_SALES_CSV


def load_raw_sales(csv_path: str | None = None) -> None:
    """Truncate and reload the raw_sales table from CSV."""
    source_path = RAW_SALES_CSV if csv_path is None else Path(csv_path)

    with source_path.open(encoding="utf-8") as file:
        rows = list(csv.DictReader(file))

    records = [
        {key: (value if value != "" else None) for key, value in row.items()}
        for row in rows
    ]

    with psycopg2.connect(**DB_CONFIG) as conn, conn.cursor() as cur:
        cur.execute("TRUNCATE raw_sales RESTART IDENTITY")
        cur.executemany(
            """
            INSERT INTO raw_sales (
                order_id, customer, email, product, category,
                quantity, unit_price, total, order_date, region, status
            )
            VALUES (
                %(order_id)s, %(customer)s, %(email)s, %(product)s, %(category)s,
                %(quantity)s, %(unit_price)s, %(total)s, %(order_date)s, %(region)s, %(status)s
            )
            """,
            records,
        )

    print(f"Loaded {len(rows)} rows into raw_sales")

