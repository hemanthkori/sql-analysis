"analysis.py" - SQL Employee Data Analysis

This script uses pandas and sqlite3 to load a CSV dataset, run SQL queries, and display the results.
It also plots the average salary by department.

Run this script from the root of the project:

    python analysis.py


import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

# Load the CSV data
emp = pd.read_csv('employee_data.csv')

# Create an in-memory SQLite database
conn = sqlite3.connect(':memory:')
emp.to_sql('employees', conn, index=False)

# Average salary by department
avg_salary = pd.read_sql_query('SELECT department, AVG(salary) AS avg_salary FROM employees GROUP BY department', conn)
print('Average salary by department:
', avg_salary)

# Top 3 highest-paid employees
top_emps = pd.read_sql_query('SELECT employee_id, department, salary FROM employees ORDER BY salary DESC LIMIT 3', conn)
print('
Top 3 highest-paid employees:
', top_emps)

# Plot the average salary by department
plt.figure()
plt.bar(avg_salary['department'], avg_salary['avg_salary'])
plt.title('Average Salary by Department')
plt.xlabel('Department')
plt.ylabel('Average Salary')
plt.tight_layout()
plt.show()

conn.close()