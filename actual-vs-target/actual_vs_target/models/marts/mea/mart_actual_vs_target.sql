
{{ config(materialized='table') }}

SELECT
    t.unit,
    t.reporting_month,
    t.data_item,
    t.monthly_target AS target,
    a.actual_value AS actual,
    CASE
        WHEN a.actual_value >= t.monthly_target THEN 'hit'
        ELSE 'miss'
    END AS status

FROM {{ source('mea', 'agreements') }} AS t

LEFT JOIN {{ ref('stg_unit__actuals') }} AS a
    ON t.unit = a.unit
    AND t.reporting_month = a.reporting_month
    AND t.data_item = a.data_item
