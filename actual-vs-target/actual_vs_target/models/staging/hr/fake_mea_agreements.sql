{{ config(materialized='table', alias='agreements') }}

SELECT
    'Unit A' AS unit,
    '2026-12' AS reporting_month,
    'revenue' AS data_item,
    100000 AS monthly_target

UNION ALL

SELECT
    'Unit A',
    '2026-12',
    'orders',
    500

UNION ALL

SELECT
    'Unit B',
    '2026-12',
    'revenue',
    150000
