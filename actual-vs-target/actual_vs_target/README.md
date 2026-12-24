# Actual vs Target – dbt Practice Project

## 1. Project Overview

This project demonstrates how to compare monthly actual performance against MEA monthly targets using dbt and DuckDB.

The project uses fake sample data for local practice. The actual company source table structure has not yet been provided.

## 2. Models Created

### Staging Layer
- `stg_unit__actuals.sql`
- Reshapes unit actual data into the standard structure:
  - `unit`
  - `reporting_month`
  - `data_item`
  - `actual_value`

### Fake MEA Source
- `fake_mea_agreements.sql`
- Creates a local DuckDB table named `agreements` with sample target records.

### Mart Layer
- `mart_actual_vs_target.sql`
- Joins MEA targets with staging actuals using:
  - `unit`
  - `reporting_month`
  - `data_item`
- Calculates `target`, `actual`, and `status`.
- Status is `hit` when actual is greater than or equal to target; otherwise, it is `miss`.
- Uses a LEFT JOIN so targets without matching actuals remain visible.

## 3. Data Quality Tests

The following tests are configured:
- `unit` – not null
- `reporting_month` – not null
- `data_item` – not null
- `status` – accepted values: `hit`, `miss` (warning severity)

## 4. Commands Tested

```powershell
dbt debug
dbt parse
dbt run
dbt test
```

All commands completed successfully.

## 5. Test Results

- Models built: 4
- Data quality tests passed: 4
- Sample comparison records: 3
- Repeated dbt run: successful
- Row count after repeated run: 3

## 6. Sample Results

| Unit | Data Item | Target | Actual | Status |
|---|---|---:|---:|---|
| Unit A | orders | 500 | 450 | miss |
| Unit A | revenue | 100000 | 105000 | hit |
| Unit B | revenue | 150000 | 140000 | miss |

## 7. Pending Work

Once the mentor provides the actual unit source database, table, and column structure:
- Update the staging model to read and reshape the real source.
- Configure the source declaration for the company environment.
- Validate the models against real data.

**Note:** This is a local DuckDB practice implementation, not a production deployment or connection to company ClickHouse.