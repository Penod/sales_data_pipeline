"""Backward-compatible script wrapper for cleaning."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from sales_pipeline.cleaning import clean_raw_sales


def main() -> None:
    clean_raw_sales()


if __name__ == "__main__":
    main()
