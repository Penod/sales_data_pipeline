"""Command line entrypoint for the sales pipeline."""
from __future__ import annotations

import argparse

from sales_pipeline.cleaning import clean_raw_sales
from sales_pipeline.ingestion import generate_sales_csv
from sales_pipeline.loading import load_raw_sales


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run the sales data pipeline.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    generate_parser = subparsers.add_parser(
        "generate",
        help="Generate raw sales CSV data.",
    )
    generate_parser.add_argument(
        "--rows",
        type=int,
        default=1000,
        help="Number of rows to generate.",
    )

    subparsers.add_parser("load", help="Load the raw CSV into PostgreSQL.")
    subparsers.add_parser("clean", help="Clean raw data into clean_sales.")
    subparsers.add_parser("run-all", help="Run generate, load, and clean in sequence.")
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "generate":
        generate_sales_csv(row_count=args.rows)
    elif args.command == "load":
        load_raw_sales()
    elif args.command == "clean":
        clean_raw_sales()
    elif args.command == "run-all":
        generate_sales_csv()
        load_raw_sales()
        clean_raw_sales()
    else:
        parser.error(f"Unknown command: {args.command}")


if __name__ == "__main__":
    main()

