from datetime import datetime

from airflow import DAG
from cosmos import DbtDag, ProjectConfig, ProfileConfig, RenderConfig
from cosmos.profiles import DuckDBUserPasswordProfileMapping


DBT_PROJECT_PATH = r"D:\Internships\dbt-internship\internship_project"


with DAG(
    dag_id="gold_hr_cosmos",
    description="Practice HR dbt mart pipeline",
    start_date=datetime(2026, 1, 1),
    schedule="0 7 * * *",
    catchup=False,
    tags=["gold", "hr"],
):

    dbt_hr = DbtDag(
        project_config=ProjectConfig(
            DBT_PROJECT_PATH
        ),
        profile_config=ProfileConfig(
            profile_name="internship_project",
            target_name="local",
            profile_mapping= DuckDBUserPasswordProfileMapping(
                conn_id="duckdb_default",
                profile_args={"schema": "main"},
            ),
        ),
        render_config=RenderConfig(
            select=["fct_employee_salary"]
        ),
        operator_args={
            "install_deps": False,
        },
    )