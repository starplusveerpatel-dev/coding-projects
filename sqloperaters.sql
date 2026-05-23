-- ARITHMETIC OPERATORS
SELECT 10 + 5 AS Addition;           -- Result: 15
SELECT 10 - 5 AS Subtraction;        -- Result: 5
SELECT 10 * 5 AS Multiplication;     -- Result: 50
SELECT 10 / 5 AS Division;           -- Result: 2
SELECT 10 % 3 AS Modulo;             -- Result: 1

SELECT price * quantity AS total_amount
FROM orders;

SELECT salary + bonus AS total_compensation
FROM employees;

-- COMPARISON OPERATORS
SELECT * FROM products WHERE price = 100;
SELECT * FROM products WHERE price != 100;
SELECT * FROM products WHERE price <> 100;
SELECT * FROM products WHERE price > 100;
SELECT * FROM products WHERE price < 100;
SELECT * FROM products WHERE price >= 100;
SELECT * FROM products WHERE price <= 100;

-- LOGICAL OPERATORS
SELECT * FROM employees 
WHERE salary > 50000 AND department = 'Sales';

SELECT * FROM products 
WHERE category = 'Electronics' OR category = 'Computers';

SELECT * FROM customers 
WHERE NOT country = 'USA';

SELECT * FROM orders 
WHERE (status = 'Shipped' OR status = 'Delivered') 
AND total_amount > 1000;

-- BETWEEN OPERATOR
SELECT * FROM products 
WHERE price BETWEEN 100 AND 500;

SELECT * FROM employees 
WHERE hire_date BETWEEN '2020-01-01' AND '2023-12-31';

-- IN OPERATOR
SELECT * FROM customers 
WHERE country IN ('USA', 'Canada', 'Mexico');

SELECT * FROM products 
WHERE product_id IN (101, 102, 103, 104);

-- LIKE OPERATOR
SELECT * FROM customers WHERE name LIKE 'J%';
SELECT * FROM products WHERE name LIKE '%phone%';
SELECT * FROM employees WHERE email LIKE '_a%';
SELECT * FROM cities WHERE name LIKE 'New%';

-- NULL OPERATORS
SELECT * FROM customers WHERE phone IS NULL;
SELECT * FROM orders WHERE shipped_date IS NOT NULL;

-- EXISTS OPERATOR
SELECT * FROM customers c
WHERE EXISTS (SELECT 1 FROM orders o WHERE o.customer_id = c.customer_id);

-- SET OPERATORS
SELECT city FROM customers
UNION
SELECT city FROM suppliers;

SELECT city FROM customers
UNION ALL
SELECT city FROM suppliers;

SELECT city FROM customers
INTERSECT
SELECT city FROM suppliers;

SELECT city FROM customers
EXCEPT
SELECT city FROM suppliers;

-- CONCATENATION OPERATOR
SELECT first_name || ' ' || last_name AS full_name FROM employees;
SELECT CONCAT(first_name, ' ', last_name) AS full_name FROM employees;
SELECT 'Customer: ' || customer_name AS label FROM customers;