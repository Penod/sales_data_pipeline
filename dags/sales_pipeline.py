"""Sales data pipeline DAG: generate -> load raw -> clean."""
from datetime import datetime

from airflow import DAG
from airflow.operators.bash import BashOperator


with DAG(
    dag_id="sales_pipeline",
    start_date=datetime(2026, 1, 1),
    schedule="@daily",
    catchup=False,
) as dag:
    generate = BashOperator(
        task_id="generate_data",
        bash_command="cd /opt/airflow && PYTHONPATH=/opt/airflow/src python -m sales_pipeline.cli generate",
    )

    load_raw = BashOperator(
        task_id="load_raw",
        bash_command="cd /opt/airflow && PYTHONPATH=/opt/airflow/src python -m sales_pipeline.cli load",
    )

    clean = BashOperator(
        task_id="clean_data",
        bash_command="cd /opt/airflow && PYTHONPATH=/opt/airflow/src python -m sales_pipeline.cli clean",
    )

    generate >> load_raw >> clean
