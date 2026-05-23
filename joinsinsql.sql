-- ============================================
-- SQL JOINS PROJECT - Employee Management System
-- ============================================

-- Create Tables
CREATE TABLE departments (
    dept_id     INT PRIMARY KEY,
    dept_name   VARCHAR(50),
    location    VARCHAR(50)
);

CREATE TABLE employees (
    emp_id      INT PRIMARY KEY,
    emp_name    VARCHAR(50),
    salary      DECIMAL(10,2),
    dept_id     INT,
    manager_id  INT
);

CREATE TABLE projects (
    project_id  INT PRIMARY KEY,
    project_name VARCHAR(50),
    dept_id     INT
);

CREATE TABLE emp_projects (
    emp_id      INT,
    project_id  INT
);

-- ============================================
-- Insert Sample Data
-- ============================================

INSERT INTO departments VALUES
(1, 'Engineering',  'New York'),
(2, 'Marketing',    'Chicago'),
(3, 'HR',           'Boston'),
(4, 'Finance',      'Dallas');

INSERT INTO employees VALUES
(101, 'Alice',   90000, 1,  NULL),
(102, 'Bob',     75000, 1,  101),
(103, 'Carol',   65000, 2,  NULL),
(104, 'David',   55000, 2,  103),
(105, 'Eve',     80000, 3,  NULL),
(106, 'Frank',   50000, NULL, 105); -- No department

INSERT INTO projects VALUES
(1001, 'Website Revamp',   1),
(1002, 'Ad Campaign',      2),
(1003, 'Budget Planning',  4); -- No employees assigned

INSERT INTO emp_projects VALUES
(101, 1001),
(102, 1001),
(103, 1002),
(104, 1002);

-- ============================================
-- 1. INNER JOIN - Employees WITH a department
-- ============================================
SELECT e.emp_name, e.salary, d.dept_name, d.location
FROM employees e
INNER JOIN departments d ON e.dept_id = d.dept_id;

-- ============================================
-- 2. LEFT JOIN - ALL employees (even without dept)
-- ============================================
SELECT e.emp_name, COALESCE(d.dept_name, 'No Dept') AS department
FROM employees e
LEFT JOIN departments d ON e.dept_id = d.dept_id;

-- ============================================
-- 3. RIGHT JOIN - ALL departments (even with no employees)
-- ============================================
SELECT COALESCE(e.emp_name, 'No Employee') AS employee, d.dept_name
FROM employees e
RIGHT JOIN departments d ON e.dept_id = d.dept_id;

-- ============================================
-- 4. FULL OUTER JOIN - Everyone & everything
-- ============================================
SELECT e.emp_name, d.dept_name
FROM employees e
FULL OUTER JOIN departments d ON e.dept_id = d.dept_id;

-- ============================================
-- 5. SELF JOIN - Employees with their Manager
-- ============================================
SELECT e.emp_name AS employee, m.emp_name AS manager
FROM employees e
LEFT JOIN employees m ON e.manager_id = m.emp_id;

-- ============================================
-- 6. MULTI-TABLE JOIN - Employees + Dept + Projects
-- ============================================
SELECT e.emp_name, d.dept_name, p.project_name
FROM employees e
INNER JOIN departments  d  ON e.dept_id    = d.dept_id
INNER JOIN emp_projects ep ON e.emp_id     = ep.emp_id
INNER JOIN projects     p  ON ep.project_id = p.project_id;

-- ============================================
-- 7. LEFT JOIN to find UNASSIGNED Projects
-- ============================================
SELECT p.project_name AS unassigned_project
FROM projects p
LEFT JOIN emp_projects ep ON p.project_id = ep.project_id
WHERE ep.emp_id IS NULL;