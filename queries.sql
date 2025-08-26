-- Average salary by department
SELECT department, AVG(salary) AS avg_salary
FROM employees
GROUP BY department;

-- Top 3 highest-paid employees
SELECT employee_id, department, salary
FROM employees
ORDER BY salary DESC
LIMIT 3;