"""Backward-compatible script wrapper for raw data loading."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from sales_pipeline.loading import load_raw_sales


def main() -> None:
    load_raw_sales()


if __name__ == "__main__":
    main()
