-- ============================================
-- BASIC SQL STATEMENTS
-- Student Management System
-- ============================================

-- ============================================
-- DDL - DATA DEFINITION LANGUAGE
-- CREATE, ALTER, DROP, TRUNCATE
-- ============================================

-- CREATE - Make a new table
CREATE TABLE students (
    student_id   INT          PRIMARY KEY,
    student_name VARCHAR(100) NOT NULL,
    age          INT,
    city         VARCHAR(50),
    grade        VARCHAR(5),
    fees_paid    DECIMAL(8,2),
    join_date    DATE
);

CREATE TABLE courses (
    course_id   INT          PRIMARY KEY,
    course_name VARCHAR(100) NOT NULL,
    duration    INT,                            -- in months
    fees        DECIMAL(8,2)
);

CREATE TABLE enrollments (
    enrollment_id INT PRIMARY KEY,
    student_id    INT,
    course_id     INT,
    enroll_date   DATE,
    score         INT
);

-- ALTER - Add a new column to existing table
ALTER TABLE students ADD COLUMN email VARCHAR(100);

-- ALTER - Modify column size
ALTER TABLE students MODIFY COLUMN city VARCHAR(100);

-- ALTER - Rename a column
ALTER TABLE students RENAME COLUMN grade TO student_grade;

-- ============================================
-- DML - DATA MANIPULATION LANGUAGE
-- INSERT, UPDATE, DELETE
-- ============================================

-- INSERT - Add single row
INSERT INTO students VALUES
(1, 'Alice',   20, 'New York',  'A', 50000, '2023-01-10', 'alice@mail.com');

-- INSERT - Add multiple rows at once
INSERT INTO students VALUES
(2, 'Bob',     22, 'Chicago',   'B', 45000, '2023-02-15', 'bob@mail.com'),
(3, 'Carol',   21, 'Boston',    'A', 50000, '2023-03-20', 'carol@mail.com'),
(4, 'David',   23, 'Dallas',    'C', 40000, '2023-04-25', 'david@mail.com'),
(5, 'Eve',     20, 'New York',  'B', 45000, '2023-05-30', 'eve@mail.com'),
(6, 'Frank',   24, 'Chicago',   'A', 50000, '2023-06-15', 'frank@mail.com'),
(7, 'Grace',   22, 'Boston',    'C', 40000, '2023-07-20', 'grace@mail.com'),
(8, 'Henry',   21, 'Dallas',    'B', 45000, '2023-08-10', 'henry@mail.com');

INSERT INTO courses VALUES
(101, 'Python Programming', 3, 15000),
(102, 'Web Development',    6, 25000),
(103, 'Data Science',       4, 20000),
(104, 'Java Programming',   3, 15000);

INSERT INTO enrollments VALUES
(1, 1, 101, '2023-01-15', 85),
(2, 1, 102, '2023-01-20', 90),
(3, 2, 101, '2023-02-20', 70),
(4, 3, 103, '2023-03-25', 95),
(5, 4, 102, '2023-04-30', 60),
(6, 5, 104, '2023-05-10', 88),
(7, 6, 103, '2023-06-20', 92),
(8, 7, 101, '2023-07-25', 55),
(9, 8, 102, '2023-08-15', 78);

-- UPDATE - Change a single value
UPDATE students
SET city = 'Houston'
WHERE student_id = 4;

-- UPDATE - Change multiple columns
UPDATE students
SET fees_paid = 55000,
    student_grade = 'A'
WHERE student_id = 3;

-- UPDATE - Change based on condition
UPDATE enrollments
SET score = score + 5
WHERE score < 60;                               -- Give 5 bonus marks to failed students

-- DELETE - Remove specific row
DELETE FROM enrollments
WHERE enrollment_id = 9;

-- DELETE - Remove based on condition
DELETE FROM students
WHERE student_grade = 'C'
AND city = 'Boston';

-- ============================================
-- DQL - DATA QUERY LANGUAGE
-- SELECT Statements
-- ============================================

-- SELECT - Get all columns
SELECT * FROM students;

-- SELECT - Get specific columns
SELECT student_name, age, city FROM students;

-- SELECT with WHERE - Filter rows
SELECT student_name, fees_paid
FROM students
WHERE fees_paid > 44000;

-- SELECT with AND / OR
SELECT student_name, city, student_grade
FROM students
WHERE city = 'New York' OR city = 'Chicago'
AND student_grade = 'A';

-- SELECT with BETWEEN
SELECT student_name, age
FROM students
WHERE age BETWEEN 20 AND 22;

-- SELECT with IN - Match from a list
SELECT student_name, city
FROM students
WHERE city IN ('New York', 'Boston', 'Dallas');

-- SELECT with LIKE - Pattern matching
SELECT student_name, email
FROM students
WHERE email LIKE '%@mail.com';                  -- Ends with @mail.com

SELECT student_name
FROM students
WHERE student_name LIKE 'A%';                   -- Starts with A

-- SELECT with IS NULL
SELECT student_name
FROM students
WHERE email IS NULL;

-- SELECT with ORDER BY - Sort results
SELECT student_name, fees_paid
FROM students
ORDER BY fees_paid DESC;                        -- Highest fees first

-- SELECT with LIMIT - Only show few rows
SELECT student_name, age
FROM students
ORDER BY age ASC
LIMIT 3;                                        -- Top 3 youngest students

-- SELECT with DISTINCT - Remove duplicates
SELECT DISTINCT city FROM students;

-- ============================================
-- AGGREGATE FUNCTIONS
-- ============================================

-- COUNT - Total number of students
SELECT COUNT(*) AS total_students FROM students;

-- SUM - Total fees collected
SELECT SUM(fees_paid) AS total_fees FROM students;

-- AVG - Average age of students
SELECT AVG(age) AS average_age FROM students;

-- MAX and MIN
SELECT MAX(fees_paid) AS highest_fee,
       MIN(fees_paid) AS lowest_fee
FROM students;

-- GROUP BY - Count students per city
SELECT city, COUNT(*) AS student_count
FROM students
GROUP BY city;

-- GROUP BY with HAVING - Filter grouped results
SELECT student_grade, AVG(fees_paid) AS avg_fees
FROM students
GROUP BY student_grade
HAVING AVG(fees_paid) > 44000;

-- ============================================
-- DCL - DATA CONTROL LANGUAGE
-- GRANT, REVOKE
-- ============================================

-- GRANT - Give permission to a user
GRANT SELECT, INSERT ON students TO 'teacher'@'localhost';

-- REVOKE - Remove permission from user
REVOKE INSERT ON students FROM 'teacher'@'localhost';

-- ============================================
-- TCL - TRANSACTION CONTROL LANGUAGE
-- COMMIT, ROLLBACK, SAVEPOINT
-- ============================================

START TRANSACTION;

    INSERT INTO students VALUES
    (9, 'Ivan', 25, 'Miami', 'B', 45000, '2024-01-01', 'ivan@mail.com');

    SAVEPOINT after_insert;                     -- Save this point

    UPDATE students SET fees_paid = 0
    WHERE student_id = 9;                       -- Oops! Wrong update

    ROLLBACK TO after_insert;                   -- Go back to savepoint

COMMIT;                                         -- Save all valid changes

-- ============================================
-- DROP & TRUNCATE
-- ============================================

-- TRUNCATE - Delete all rows but keep table
TRUNCATE TABLE enrollments;

-- DROP - Delete entire table permanently
DROP TABLE enrollments;
DROP TABLE courses;
DROP TABLE students;