
{{ config(materialized='table') }}

SELECT
    'Unit A' AS unit,
    '2026-12' AS reporting_month,
    'revenue' AS data_item,
    105000 AS actual_value

UNION ALL

SELECT
    'Unit A',
    '2026-12',
    'orders',
    450

UNION ALL

SELECT
    'Unit B',
    '2026-12',
    'revenue',
    140000
