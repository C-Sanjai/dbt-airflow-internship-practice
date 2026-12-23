{{ config(materialized='view') }}

SELECT
    employee_id,
    employee_name,
    department,
    salary
FROM {{ source('hr', 'employees') }}