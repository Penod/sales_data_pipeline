"""Backward-compatible script wrapper for data generation."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from sales_pipeline.ingestion import generate_sales_csv


def main() -> None:
    generate_sales_csv()


if __name__ == "__main__":
    main()
