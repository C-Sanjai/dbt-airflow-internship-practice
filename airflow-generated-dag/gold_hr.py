from datetime import datetime

from airflow import DAG
from airflow.operators.empty import EmptyOperator


with DAG(
    dag_id="gold_hr",
    description="Practice HR dbt pipeline",
    start_date=datetime(2026, 1, 1),
    schedule="0 7 * * *",
    catchup=False,
    tags=["gold", "hr"],
) as dag:

    start = EmptyOperator(
        task_id="start"
    )

    finish = EmptyOperator(
        task_id="finish"
    )

    start >> finish