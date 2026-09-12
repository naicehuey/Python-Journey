-- ================================================
-- File: basic_joins.sql
-- Database: PracticeDB
-- Topics: JOIN, WHERE, ORDER BY, HAVING,
--         GROUP BY, AGGREGATIONS
-- ================================================

CREATE TABLE Departments (
    department_id INTEGER PRIMARY KEY,
    department_name TEXT,
    location TEXT
);

CREATE TABLE Special_Employees (
    employee_id INTEGER PRIMARY KEY,
    employee_name TEXT,
    salary NUMERIC,
    department_id INTEGER REFERENCES Departments(department_id)
);

INSERT INTO Departments VALUES
(1, 'I.T Department', 'Lilongwe'),
(2, 'H.R Department', 'Blantyre'),
(3, 'Accounts Department', 'Mzuzu'),
(4, 'Agents Department', 'Lilongwe');

INSERT INTO Special_Employees VALUES
(1, 'John Wick', 15000, 1),
(2, 'Bruce Wayne', 25000, 2),
(3, 'Peter Parker', 17000, 1),
(4, 'Miles Morales', 12000, 4),
(5, 'Tony Stark', 23000, 2),
(6, 'Clark Kent', 20000, 3);

-- 1. Get employee name and their department name
SELECT employee_name, department_name
FROM Special_Employees
JOIN Departments
ON Special_Employees.department_id = Departments.department_id;

-- 2. Get employee name, department name and location
SELECT employee_name, department_name, location
FROM Special_Employees
JOIN Departments
ON Special_Employees.department_id = Departments.department_id;

-- 3. Get only employees in I.T Department
SELECT employee_name, department_name
FROM Special_Employees
JOIN Departments
ON Special_Employees.department_id = Departments.department_id
WHERE department_name = 'I.T Department';

-- 4. Get employee name, department and salary
--    ordered by salary highest to lowest
SELECT employee_name, department_name, salary
FROM Special_Employees
JOIN Departments
ON Special_Employees.department_id = Departments.department_id
ORDER BY salary DESC;

-- 5. Count employees per department
SELECT department_name, COUNT(employee_name) AS employees_in_department
FROM Special_Employees
JOIN Departments
ON Special_Employees.department_id = Departments.department_id
GROUP BY department_name;

-- 6. Departments where average salary is above 19000
SELECT department_name, AVG(salary) AS average_salary
FROM Special_Employees
JOIN Departments
ON Special_Employees.department_id = Departments.department_id
GROUP BY department_name
HAVING AVG(salary) > 19000;