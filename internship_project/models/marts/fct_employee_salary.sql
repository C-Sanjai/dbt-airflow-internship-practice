
{{ config(materialized='table') }}

SELECT
    employee_id,
    employee_name,
    department,
    salary,
    CASE
        WHEN salary >= 40000 THEN 'High'
        ELSE 'Standard'
    END AS salary_category
FROM {{ ref('stg_employees') }}
