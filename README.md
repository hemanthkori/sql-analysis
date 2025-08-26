# SQL Employee Data Analysis 💼

This project showcases how SQL can be used to explore and analyse a small employee dataset. We'll calculate summary statistics, identify top earners, and visualise results using Python.

## Tools & Libraries 🔧

- **SQLite** for running SQL queries on the dataset
- **Pandas** for data manipulation
- **Matplotlib** for visualisation

## Dataset 📂

The dataset (`employee_data.csv`) contains 10 fictional employees with the following columns:

- `employee_id` – unique identifier
- `department` – department name
- `salary` – annual salary in USD
- `years_at_company` – number of years the employee has worked at the company

## Steps/Methodology 📑

1. **Load the data** into an in-memory SQLite database.
2. **Query average salary by department** using SQL `GROUP BY` clause.
3. **Find top 3 highest-paid employees** using `ORDER BY` and `LIMIT`.
4. **Visualise** the average salary by department with a bar chart.

### Example Queries 📜

```sql
-- Average salary by department
SELECT department, AVG(salary) AS avg_salary
FROM employees
GROUP BY department;

-- Top 3 highest-paid employees
SELECT employee_id, department, salary
FROM employees
ORDER BY salary DESC
LIMIT 3;
```

## Key Insights 💡

- The Finance and IT departments have the highest average salaries among the sample data.
- Marketing has the lowest average salary, indicating budget allocation differences across departments.

## Visuals 🖼

![Average Salary by Department](images/avg_salary_bar.png)

## Running the Queries ⚙️

To explore on your own, import `employee_data.csv` into your SQL database and run the provided queries in `queries.sql`. You can also use the included `analysis.py` script to reproduce the results and generate the visualisation.