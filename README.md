# dbt and Airflow Internship Practice

A local practice project for building dbt staging and mart models and generating example Apache Airflow DAGs.

## Contents

- `internship_project/`: dbt project with staging and mart models
- `airflow-generated-dag/`: generated Airflow DAG examples
- `internship_project/evidence/`: screenshots from the local practice work

## Highlights

- Created a `stg_employees` staging view
- Created a `fct_employee_salary` mart table
- Added `not_null`, `unique`, and `accepted_values` dbt tests
- Recorded 11 passing dbt tests
- Created `gold_hr.py` and `gold_hr_cosmos.py`
- Used DuckDB for local development instead of the company ClickHouse database

## Limitations

This is a local learning exercise. Airflow and Astronomer Cosmos were not installed, so the DAGs were syntax-checked but not executed in a running Airflow instance.
