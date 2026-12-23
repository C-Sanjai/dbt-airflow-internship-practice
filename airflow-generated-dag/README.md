# dbt and Airflow Internship Practice

## Overview

This project is a local practice exercise based on the internship task, "Creating a dbt Model and Getting It Into Airflow."

The goal was to practise creating dbt staging and mart models, writing tests, and understanding how dbt models connect to Airflow DAGs.

## Project Structure

### Staging Model
- Model: `stg_employees`
- Reads employee data from the `employees` source table.
- Uses `source()` to reference the raw source.
- Materialized as a view.

### Mart Model
- Model: `fct_employee_salary`
- Reads from `stg_employees`.
- Creates salary categories using SQL CASE logic.
- Uses `ref()` to reference the staging model.
- Materialized as a table.

## Tests

The following dbt tests were configured and run successfully:
- `not_null`
- `unique`
- `accepted_values`

**Result: 11 tests passed.**

## Airflow Practice

Two example DAG files were created:
- `gold_hr.py`
- `gold_hr_cosmos.py`

Both files passed Python syntax checks using `py_compile`.

Note: Airflow and Astronomer Cosmos were not installed. The DAGs were not executed in a running Airflow instance.

## Local Environment

- Python 3.13
- dbt Core
- dbt-duckdb
- DuckDB

DuckDB was used for local practice instead of the company's ClickHouse database.

## Evidence

Screenshots of the local practice work are saved in the `evidence` folder.

## Limitations

This is a local learning exercise. It was not deployed to the company's repositories, ClickHouse database, or Airflow environment because GitHub access was not available.