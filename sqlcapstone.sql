-- ============================================
-- UNIVERSITY COURSE MANAGEMENT SYSTEM
-- Capstone Concept: Complete Database Design
-- ============================================

-- 1. CREATE TABLES
-- ============================================

CREATE TABLE departments (
  dept_id INT PRIMARY KEY AUTO_INCREMENT,
  dept_name VARCHAR(100) NOT NULL UNIQUE,
  dept_head VARCHAR(100),
  budget DECIMAL(10, 2),
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE instructors (
  instructor_id INT PRIMARY KEY AUTO_INCREMENT,
  first_name VARCHAR(50) NOT NULL,
  last_name VARCHAR(50) NOT NULL,
  email VARCHAR(100) UNIQUE NOT NULL,
  phone VARCHAR(15),
  dept_id INT NOT NULL,
  hire_date DATE,
  salary DECIMAL(10, 2),
  FOREIGN KEY (dept_id) REFERENCES departments(dept_id) ON DELETE CASCADE
);

CREATE TABLE students (
  student_id INT PRIMARY KEY AUTO_INCREMENT,
  first_name VARCHAR(50) NOT NULL,
  last_name VARCHAR(50) NOT NULL,
  email VARCHAR(100) UNIQUE NOT NULL,
  phone VARCHAR(15),
  enrollment_date DATE NOT NULL,
  gpa DECIMAL(3, 2),
  status ENUM('Active', 'Inactive', 'Graduated') DEFAULT 'Active'
);

CREATE TABLE courses (
  course_id INT PRIMARY KEY AUTO_INCREMENT,
  course_code VARCHAR(10) UNIQUE NOT NULL,
  course_name VARCHAR(100) NOT NULL,
  description TEXT,
  credits INT NOT NULL,
  dept_id INT NOT NULL,
  instructor_id INT,
  max_capacity INT DEFAULT 30,
  semester VARCHAR(20),
  FOREIGN KEY (dept_id) REFERENCES departments(dept_id),
  FOREIGN KEY (instructor_id) REFERENCES instructors(instructor_id) ON DELETE SET NULL
);

CREATE TABLE enrollments (
  enrollment_id INT PRIMARY KEY AUTO_INCREMENT,
  student_id INT NOT NULL,
  course_id INT NOT NULL,
  enrollment_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  grade VARCHAR(2),
  points DECIMAL(3, 2),
  status ENUM('Enrolled', 'Dropped', 'Completed') DEFAULT 'Enrolled',
  FOREIGN KEY (student_id) REFERENCES students(student_id) ON DELETE CASCADE,
  FOREIGN KEY (course_id) REFERENCES courses(course_id) ON DELETE CASCADE,
  UNIQUE(student_id, course_id)
);

CREATE TABLE prerequisites (
  prerequisite_id INT PRIMARY KEY AUTO_INCREMENT,
  course_id INT NOT NULL,
  prerequisite_course_id INT NOT NULL,
  FOREIGN KEY (course_id) REFERENCES courses(course_id) ON DELETE CASCADE,
  FOREIGN KEY (prerequisite_course_id) REFERENCES courses(course_id) ON DELETE CASCADE
);

CREATE TABLE grades_scale (
  grade_id INT PRIMARY KEY AUTO_INCREMENT,
  grade VARCHAR(2) NOT NULL UNIQUE,
  points DECIMAL(3, 2) NOT NULL,
  min_percentage INT NOT NULL
);

-- 2. INSERT SAMPLE DATA
-- ============================================

INSERT INTO departments (dept_name, dept_head, budget) VALUES
('Computer Science', 'Dr. John Smith', 500000),
('Business Administration', 'Dr. Sarah Johnson', 400000),
('Engineering', 'Dr. Michael Brown', 600000);

INSERT INTO instructors (first_name, last_name, email, dept_id, hire_date, salary) VALUES
('John', 'Smith', 'j.smith@uni.edu', 1, '2015-01-15', 85000),
('Sarah', 'Johnson', 'sarah.j@uni.edu', 2, '2018-08-20', 82000),
('Michael', 'Brown', 'm.brown@uni.edu', 3, '2016-09-10', 88000);

INSERT INTO students (first_name, last_name, email, enrollment_date, gpa, status) VALUES
('Alice', 'Anderson', 'alice@uni.edu', '2022-09-01', 3.8, 'Active'),
('Bob', 'Wilson', 'bob@uni.edu', '2021-09-01', 3.5, 'Active'),
('Carol', 'Davis', 'carol@uni.edu', '2022-09-01', 3.9, 'Active');

INSERT INTO courses (course_code, course_name, credits, dept_id, instructor_id, max_capacity, semester) VALUES
('CS101', 'Introduction to Programming', 3, 1, 1, 30, 'Fall 2024'),
('CS201', 'Data Structures', 4, 1, 1, 25, 'Spring 2025'),
('BUS101', 'Business Fundamentals', 3, 2, 2, 35, 'Fall 2024'),
('ENG101', 'Engineering Basics', 4, 3, 3, 28, 'Fall 2024');

INSERT INTO enrollments (student_id, course_id, grade, points, status) VALUES
(1, 1, 'A', 4.0, 'Completed'),
(1, 2, 'A-', 3.7, 'Enrolled'),
(2, 1, 'B+', 3.3, 'Completed'),
(3, 1, 'A', 4.0, 'Completed'),
(3, 3, 'A', 4.0, 'Enrolled');

INSERT INTO grades_scale (grade, points, min_percentage) VALUES
('A', 4.0, 90),
('A-', 3.7, 87),
('B+', 3.3, 83),
('B', 3.0, 80),
('C', 2.0, 70),
('F', 0.0, 0);

-- 3. QUERIES & ANALYTICS
-- ============================================

-- Query 1: Student Performance Report
SELECT 
  s.student_id,
  CONCAT(s.first_name, ' ', s.last_name) AS student_name,
  s.gpa,
  COUNT(e.enrollment_id) AS courses_taken,
  AVG(e.points) AS avg_grade_points
FROM students s
LEFT JOIN enrollments e ON s.student_id = e.student_id
GROUP BY s.student_id
ORDER BY s.gpa DESC;

-- Query 2: Course Enrollment Status
SELECT 
  c.course_code,
  c.course_name,
  CONCAT(i.first_name, ' ', i.last_name) AS instructor_name,
  c.max_capacity,
  COUNT(e.enrollment_id) AS enrolled_students,
  ROUND((COUNT(e.enrollment_id) / c.max_capacity * 100), 2) AS occupancy_percentage
FROM courses c
LEFT JOIN instructors i ON c.instructor_id = i.instructor_id
LEFT JOIN enrollments e ON c.course_id = e.course_id AND e.status = 'Enrolled'
GROUP BY c.course_id;

-- Query 3: Department Performance
SELECT 
  d.dept_name,
  COUNT(DISTINCT i.instructor_id) AS total_instructors,
  COUNT(DISTINCT c.course_id) AS total_courses,
  COUNT(DISTINCT e.student_id) AS unique_students,
  ROUND(AVG(s.gpa), 2) AS avg_student_gpa
FROM departments d
LEFT JOIN instructors i ON d.dept_id = i.dept_id
LEFT JOIN courses c ON d.dept_id = c.dept_id
LEFT JOIN enrollments e ON c.course_id = e.course_id
LEFT JOIN students s ON e.student_id = s.student_id
GROUP BY d.dept_id;

-- Query 4: Top Performers
SELECT 
  CONCAT(s.first_name, ' ', s.last_name) AS student_name,
  s.gpa,
  COUNT(e.enrollment_id) AS courses_completed,
  GROUP_CONCAT(c.course_code) AS courses_list
FROM students s
JOIN enrollments e ON s.student_id = e.student_id
JOIN courses c ON e.course_id = c.course_id
WHERE e.status = 'Completed' AND s.gpa >= 3.7
GROUP BY s.student_id
ORDER BY s.gpa DESC;

-- Query 5: Instructor Workload
SELECT 
  CONCAT(i.first_name, ' ', i.last_name) AS instructor_name,
  d.dept_name,
  COUNT(c.course_id) AS courses_teaching,
  SUM(c.credits) AS total_credits,
  COUNT(DISTINCT e.student_id) AS total_students,
  i.salary
FROM instructors i
JOIN departments d ON i.dept_id = d.dept_id
LEFT JOIN courses c ON i.instructor_id = c.instructor_id
LEFT JOIN enrollments e ON c.course_id = e.course_id
GROUP BY i.instructor_id;

-- 4. STORED PROCEDURES
-- ============================================

-- Procedure 1: Enroll Student in Course
DELIMITER //
CREATE PROCEDURE EnrollStudent(
  IN p_student_id INT,
  IN p_course_id INT
)
BEGIN
  DECLARE v_capacity INT;
  DECLARE v_enrolled INT;
  
  SELECT max_capacity INTO v_capacity FROM courses WHERE course_id = p_course_id;
  SELECT COUNT(*) INTO v_enrolled FROM enrollments 
    WHERE course_id = p_course_id AND status = 'Enrolled';
  
  IF v_enrolled < v_capacity THEN
    INSERT INTO enrollments (student_id, course_id, status)
    VALUES (p_student_id, p_course_id, 'Enrolled');
    SELECT 'Enrollment successful' AS message;
  ELSE
    SELECT 'Course is full' AS message;
  END IF;
END //
DELIMITER ;

-- Procedure 2: Calculate Student GPA
DELIMITER //
CREATE PROCEDURE CalculateStudentGPA(IN p_student_id INT)
BEGIN
  UPDATE students
  SET gpa = (
    SELECT AVG(points) 
    FROM enrollments 
    WHERE student_id = p_student_id AND status = 'Completed'
  )
  WHERE student_id = p_student_id;
END //
DELIMITER ;

-- 5. INDEXES & OPTIMIZATION
-- ============================================

CREATE INDEX idx_student_email ON students(email);
CREATE INDEX idx_course_code ON courses(course_code);
CREATE INDEX idx_enrollment_student ON enrollments(student_id);
CREATE INDEX idx_enrollment_course ON enrollments(course_id);
CREATE INDEX idx_instructor_dept ON instructors(dept_id);

-- 6. VIEWS
-- ============================================

CREATE VIEW student_transcript AS
SELECT 
  s.student_id,
  CONCAT(s.first_name, ' ', s.last_name) AS student_name,
  c.course_code,
  c.course_name,
  e.grade,
  e.points,
  c.credits,
  e.enrollment_date
FROM students s
JOIN enrollments e ON s.student_id = e.student_id
JOIN courses c ON e.course_id = c.course_id
ORDER BY s.student_id, e.enrollment_date;

CREATE VIEW department_summary AS
SELECT 
  d.dept_name,
  COUNT(DISTINCT i.instructor_id) AS instructors,
  COUNT(DISTINCT c.course_id) AS courses,
  d.budget
FROM departments d
LEFT JOIN instructors i ON d.dept_id = i.dept_id
LEFT JOIN courses c ON d.dept_id = c.dept_id
GROUP BY d.dept_id;

-- ============================================
-- END OF CAPSTONE PROJECT
-- ============================================