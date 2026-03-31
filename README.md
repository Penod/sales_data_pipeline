# Sales Data Pipeline

A portfolio-ready data engineering project that simulates a messy sales workflow and turns it into clean, analysis-ready data using Python, PostgreSQL, SQL, and Apache Airflow.

## Overview

This project demonstrates a small end-to-end ETL pipeline:

- Generate intentionally messy sales data
- Load raw records into PostgreSQL
- Clean and deduplicate records into a structured table
- Orchestrate the workflow with Airflow
- Analyze results with SQL

It is designed to show practical data engineering skills around ingestion, data quality, orchestration, and local development with containers.

## Tech Stack

- Python
- PostgreSQL
- Apache Airflow
- Docker Compose
- SQL
- `uv` for Python environment management

## Pipeline Flow

```text
generate_data -> load_raw -> clean_data
```

## Project Structure

```text
sales-pipeline-practice-master/
|-- dags/
|   `-- sales_pipeline.py
|-- images/
|   |-- airflow-dag-success.png
|   |-- airflow-dag-success2.png
|   |-- clean-sales-sample.png
|   `-- revenue-by-category.png
|-- infrastructure/
|   `-- docker/
|       `-- init.sql
|-- src/
|   |-- ingestion/
|   |   |-- generate_data.py
|   |   `-- load_raw.py
|   |-- processing/
|   |   |-- analysis.sql
|   |   `-- clean.py
|   `-- sales_pipeline/
|       |-- cli.py
|       |-- cleaning.py
|       |-- config.py
|       |-- ingestion.py
|       `-- loading.py
|-- tests/
|   `-- data/
|-- README.md
|-- docker-compose.yml
|-- main.py
`-- pyproject.toml
```

## Setup

From the project root, install Python dependencies:

```bash
uv sync
```

Start PostgreSQL and Airflow:

```bash
docker compose up -d
```

Airflow runs locally at [http://localhost:8081](http://localhost:8081).

Default local login:

- Username: `admin`
- Password: `admin`

## Running The Pipeline

In this project, the most reliable local commands are the script-based ones below.

### 1. Generate Raw Sales Data

```bash
uv run python "src/ingestion/generate_data.py"
```

This creates:

```text
tests/data/raw_sales.csv
```

### 2. Load Raw Data Into PostgreSQL

```bash
uv run python "src/ingestion/load_raw.py"
```

### 3. Clean The Data

```bash
uv run python "src/processing/clean.py"
```

## Running The DAG In Airflow

1. Open [http://localhost:8081](http://localhost:8081)
2. Log in with `admin` / `admin`
3. Find the `sales_pipeline` DAG
4. Turn it on if paused
5. Click `Trigger DAG`
6. Confirm `generate_data`, `load_raw`, and `clean_data` finish successfully

## SQL Verification

Open a Postgres shell:

```bash
docker exec -it sales_postgres psql -U sales -d sales_db
```

Useful verification queries:

```sql
SELECT COUNT(*) AS raw_count FROM raw_sales;
SELECT COUNT(*) AS clean_count FROM clean_sales;
SELECT * FROM clean_sales LIMIT 10;
```

Portfolio-friendly analysis query:

```sql
SELECT
    category,
    COUNT(*) AS total_orders,
    SUM(quantity) AS units_sold,
    ROUND(SUM(total)::NUMERIC, 2) AS revenue
FROM clean_sales
WHERE category IS NOT NULL
GROUP BY category
ORDER BY revenue DESC;
```

## Example Deliverables

- Airflow DAG run with all tasks green
- Sample rows from `clean_sales`
- Revenue by category SQL output

## Screenshots

### Airflow DAG Run
![Airflow DAG run](images/airflow-dag-success.png)

![Airflow DAG run](images/airflow-dag-success2.png)

### Clean Sales Sample
![Clean sales sample](images/clean-sales-sample.png)

### Revenue by Category
![Revenue by category](images/revenue-by-category.png)


## Local Database Defaults

- Host: `localhost`
- Port: `5432`
- Database: `sales_db`
- User: `sales`
- Password: `sales`

These credentials are for local development only.

## Notes

- Airflow is provided through Docker, so no separate desktop Airflow installation is required.
- On first startup, Airflow may take a minute or two to initialize.
- This project is intended for local development and demonstration purposes.
