"""Optional Airflow orchestration example.

Business logic lives in src/pipeline.py and is testable without Airflow.
"""

from datetime import datetime

from airflow import DAG
from airflow.operators.bash import BashOperator

with DAG(
    dag_id="race_operations_analytics",
    start_date=datetime(2024, 1, 1),
    schedule="@daily",
    catchup=False,
    tags=["analytics", "sports", "data-quality"],
) as dag:
    run_pipeline = BashOperator(
        task_id="run_validated_pipeline",
        bash_command="cd /opt/race-analytics && python -m src.pipeline",
    )

