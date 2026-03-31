"""Shared project paths and database configuration."""
from __future__ import annotations

import os
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / "tests" / "data"
RAW_SALES_CSV = DATA_DIR / "raw_sales.csv"

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "port": int(os.getenv("DB_PORT", "5432")),
    "dbname": os.getenv("DB_NAME", "sales_db"),
    "user": os.getenv("DB_USER", "sales"),
    "password": os.getenv("DB_PASSWORD", "sales"),
}

