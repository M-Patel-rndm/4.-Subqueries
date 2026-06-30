# advanced_queries.py

print("1. Find employees earning more than average salary")

query1 = """
SELECT *
FROM employees
WHERE salary >
(
    SELECT AVG(salary)
    FROM employees
);
"""

print(query1)


print("2. Find department with highest total salary")

query2 = """
SELECT dept_id,
       SUM(salary) AS total_salary
FROM employees
GROUP BY dept_id
ORDER BY total_salary DESC
LIMIT 1;
"""

print(query2)


print("3. Display employee with second highest salary")

query3 = """
SELECT *
FROM employees
ORDER BY salary DESC
LIMIT 1 OFFSET 1;
"""

print(query3)


print("4. Display employees working in the same department as 'Amit'")

query4 = """
SELECT *
FROM employees
WHERE dept_id =
(
    SELECT dept_id
    FROM employees
    WHERE emp_name = 'Amit'
);
"""

print(query4)