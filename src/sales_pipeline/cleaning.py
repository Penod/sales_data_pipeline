"""Clean raw_sales records and load them into clean_sales."""
from __future__ import annotations

import re

import psycopg2
from dateutil import parser as dateparser

from sales_pipeline.config import DB_CONFIG


WORD_TO_INT = {
    "one": 1,
    "two": 2,
    "three": 3,
    "four": 4,
    "five": 5,
    "six": 6,
    "seven": 7,
    "eight": 8,
    "nine": 9,
    "ten": 10,
}

STATUS_MAP = {
    "completed": "completed",
    "complet ed": "completed",
    "pending": "pending",
    "cancelled": "cancelled",
}


def clean_quantity(value: str | None) -> int | None:
    if not value:
        return None
    value = value.strip().lower()
    if value in WORD_TO_INT:
        return WORD_TO_INT[value]
    try:
        quantity = int(float(value))
        return quantity if quantity > 0 else None
    except ValueError:
        return None


def clean_price(value: str | None) -> float | None:
    if not value:
        return None
    value = re.sub(r"[^\d.,]", "", value.strip()).replace(",", ".")
    try:
        return round(float(value), 2)
    except ValueError:
        return None


def clean_date(value: str | None):
    if not value:
        return None
    try:
        return dateparser.parse(value, dayfirst=False).date()
    except Exception:
        return None


def clean_text(value: str | None) -> str | None:
    if not value:
        return None
    return value.strip().title() or None


def clean_status(value: str | None) -> str | None:
    if not value:
        return None
    return STATUS_MAP.get(value.strip().lower())


def clean_email(value: str | None) -> str | None:
    if not value:
        return None
    email = value.strip().lower().replace(" ", "")
    return email if re.match(r"[^@]+@[^@]+\.[^@]+", email) else None


def clean_row(row: dict) -> dict | None:
    """Normalize one raw sales record."""
    order_id = row["order_id"]
    if not order_id:
        return None

    quantity = clean_quantity(row["quantity"])
    unit_price = clean_price(row["unit_price"])

    return {
        "order_id": order_id.strip(),
        "customer": clean_text(row["customer"]),
        "email": clean_email(row["email"]),
        "product": clean_text(row["product"]),
        "category": clean_text(row["category"]),
        "quantity": quantity,
        "unit_price": unit_price,
        "total": clean_price(row["total"]) or (round(quantity * unit_price, 2) if quantity and unit_price else None),
        "order_date": clean_date(row["order_date"]),
        "region": clean_text(row["region"]),
        "status": clean_status(row["status"]),
    }


def clean_raw_sales() -> None:
    """Read raw_sales, normalize rows, deduplicate, and write clean_sales."""
    with psycopg2.connect(**DB_CONFIG) as conn, conn.cursor() as cur:
        cur.execute(
            """
            SELECT order_id, customer, email, product, category,
                   quantity, unit_price, total, order_date, region, status
            FROM raw_sales
            """
        )
        columns = [desc[0] for desc in cur.description]
        raw_rows = [dict(zip(columns, row)) for row in cur.fetchall()]

    cleaned_rows = [clean_row(row) for row in raw_rows]

    seen_order_ids = set()
    deduped_rows = []
    for row in cleaned_rows:
        if row and row["order_id"] not in seen_order_ids:
            seen_order_ids.add(row["order_id"])
            deduped_rows.append(row)

    with psycopg2.connect(**DB_CONFIG) as conn, conn.cursor() as cur:
        cur.execute("TRUNCATE clean_sales RESTART IDENTITY")
        cur.executemany(
            """
            INSERT INTO clean_sales (
                order_id, customer, email, product, category,
                quantity, unit_price, total, order_date, region, status
            )
            VALUES (
                %(order_id)s, %(customer)s, %(email)s, %(product)s, %(category)s,
                %(quantity)s, %(unit_price)s, %(total)s, %(order_date)s, %(region)s, %(status)s
            )
            """,
            deduped_rows,
        )

    dropped_rows = len(raw_rows) - len(deduped_rows)
    print(
        f"Raw rows: {len(raw_rows)} -> Cleaned: {len(deduped_rows)} "
        f"(dropped {dropped_rows} duplicates/invalid)"
    )

