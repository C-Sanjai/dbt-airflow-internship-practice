import duckdb

# Connect to the local database
con = duckdb.connect("local.duckdb")

# Create employee table
con.execute("""
CREATE TABLE IF NOT EXISTS employees (
    employee_id INTEGER,
    employee_name VARCHAR,
    department VARCHAR,
    salary INTEGER
)
""")

# Insert employee records
con.execute("""
INSERT INTO employees VALUES
(1, 'Sanjai', 'Engineering', 45000),
(2, 'Priya', 'HR', 38000),
(3, 'Arun', 'Finance', 42000),
(4, 'Sneha', 'Marketing', 50000),
(5, 'Vikram', 'Engineering', 55000)
""")

# Display records
result = con.execute("SELECT * FROM employees").fetchall()

print("Employee records:")
for row in result:
    print(row)

con.close()