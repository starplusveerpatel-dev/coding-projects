-- ============================================
-- COMPLEX SQL STATEMENTS
-- Hospital Management System
-- ============================================

-- ============================================
-- CREATE TABLES
-- ============================================

CREATE TABLE doctors (
    doctor_id   INT          PRIMARY KEY,
    doctor_name VARCHAR(100) NOT NULL,
    specialty   VARCHAR(100),
    experience  INT,                            -- in years
    salary      DECIMAL(10,2),
    dept_id     INT
);

CREATE TABLE departments (
    dept_id     INT          PRIMARY KEY,
    dept_name   VARCHAR(100) NOT NULL,
    floor_no    INT,
    budget      DECIMAL(12,2)
);

CREATE TABLE patients (
    patient_id   INT          PRIMARY KEY,
    patient_name VARCHAR(100) NOT NULL,
    age          INT,
    gender       VARCHAR(10),
    city         VARCHAR(50),
    blood_group  VARCHAR(5)
);

CREATE TABLE appointments (
    appt_id     INT          PRIMARY KEY,
    patient_id  INT,
    doctor_id   INT,
    appt_date   DATE,
    status      VARCHAR(20),                   -- Scheduled, Completed, Cancelled
    fees        DECIMAL(8,2)
);

CREATE TABLE prescriptions (
    prescription_id INT        PRIMARY KEY,
    appt_id         INT,
    medicine_name   VARCHAR(100),
    dosage          VARCHAR(50),
    days            INT,
    cost            DECIMAL(8,2)
);

CREATE TABLE medical_records (
    record_id    INT          PRIMARY KEY,
    patient_id   INT,
    doctor_id    INT,
    diagnosis    VARCHAR(200),
    admit_date   DATE,
    discharge_date DATE,
    bill_amount  DECIMAL(10,2)
);

-- ============================================
-- INSERT DATA
-- ============================================

INSERT INTO departments VALUES
(1, 'Cardiology',    3, 5000000),
(2, 'Neurology',     4, 4500000),
(3, 'Orthopedics',   2, 3000000),
(4, 'Pediatrics',    1, 3500000),
(5, 'General',       1, 2000000);

INSERT INTO doctors VALUES
(1,  'Dr. Smith',   'Cardiologist',   15, 150000, 1),
(2,  'Dr. Jones',   'Neurologist',    10, 130000, 2),
(3,  'Dr. Brown',   'Orthopedic',     8,  110000, 3),
(4,  'Dr. Taylor',  'Pediatrician',   12, 120000, 4),
(5,  'Dr. White',   'Cardiologist',   20, 180000, 1),
(6,  'Dr. Harris',  'Neurologist',    5,  100000, 2),
(7,  'Dr. Martin',  'General',        3,  80000,  5),
(8,  'Dr. Wilson',  'Orthopedic',     18, 160000, 3);

INSERT INTO patients VALUES
(1,  'Alice',   45, 'Female', 'New York',  'A+'),
(2,  'Bob',     60, 'Male',   'Chicago',   'B+'),
(3,  'Carol',   35, 'Female', 'Boston',    'O+'),
(4,  'David',   50, 'Male',   'Dallas',    'AB+'),
(5,  'Eve',     28, 'Female', 'New York',  'A-'),
(6,  'Frank',   70, 'Male',   'Chicago',   'B-'),
(7,  'Grace',   40, 'Female', 'Boston',    'O-'),
(8,  'Henry',   55, 'Male',   'Dallas',    'A+'),
(9,  'Ivy',     32, 'Female', 'Miami',     'B+'),
(10, 'Jack',    65, 'Male',   'Houston',   'AB-');

INSERT INTO appointments VALUES
(1,  1,  1,  '2024-01-10', 'Completed',  500),
(2,  2,  2,  '2024-01-15', 'Completed',  600),
(3,  3,  3,  '2024-01-20', 'Cancelled',  400),
(4,  4,  4,  '2024-02-05', 'Completed',  450),
(5,  5,  1,  '2024-02-10', 'Completed',  500),
(6,  6,  5,  '2024-02-15', 'Scheduled',  550),
(7,  7,  2,  '2024-03-01', 'Completed',  600),
(8,  8,  8,  '2024-03-10', 'Completed',  700),
(9,  9,  6,  '2024-03-15', 'Scheduled',  480),
(10, 10, 7,  '2024-03-20', 'Completed',  300),
(11, 1,  5,  '2024-04-01', 'Completed',  550),
(12, 2,  1,  '2024-04-10', 'Cancelled',  500);

INSERT INTO prescriptions VALUES
(1,  1,  'Aspirin',      '75mg',  30, 200),
(2,  1,  'Atorvastatin', '10mg',  30, 350),
(3,  2,  'Gabapentin',   '300mg', 15, 500),
(4,  4,  'Amoxicillin',  '250mg', 7,  150),
(5,  5,  'Metoprolol',   '25mg',  30, 280),
(6,  7,  'Levetiracetam','500mg', 30, 600),
(7,  8,  'Ibuprofen',    '400mg', 10, 180),
(8,  10, 'Paracetamol',  '500mg', 5,  100),
(9,  11, 'Amlodipine',   '5mg',   30, 320);

INSERT INTO medical_records VALUES
(1,  1,  1,  'Hypertension',      '2024-01-10', '2024-01-15', 25000),
(2,  2,  2,  'Migraine',          '2024-01-15', '2024-01-18', 18000),
(3,  4,  4,  'Flu',               '2024-02-05', '2024-02-07', 8000),
(4,  5,  1,  'Heart Arrhythmia',  '2024-02-10', '2024-02-18', 45000),
(5,  7,  2,  'Epilepsy',          '2024-03-01', '2024-03-10', 35000),
(6,  8,  8,  'Fracture',          '2024-03-10', '2024-03-20', 30000),
(7,  10, 7,  'Viral Fever',       '2024-03-20', '2024-03-22', 6000),
(8,  1,  5,  'Chest Pain',        '2024-04-01', '2024-04-05', 40000);

-- ============================================
-- 1. SUBQUERY - Doctors earning above average
-- ============================================
SELECT doctor_name, specialty, salary
FROM doctors
WHERE salary > (
    SELECT AVG(salary) FROM doctors           -- Inner query runs first
);

-- ============================================
-- 2. SUBQUERY IN FROM (Derived Table)
-- ============================================
SELECT dept_summary.specialty,
       dept_summary.doctor_count,
       dept_summary.avg_salary
FROM (
    SELECT specialty,
           COUNT(*)       AS doctor_count,
           AVG(salary)    AS avg_salary
    FROM doctors
    GROUP BY specialty
) AS dept_summary
WHERE dept_summary.doctor_count >= 2;

-- ============================================
-- 3. CORRELATED SUBQUERY
-- Patients whose bill is above avg bill of their doctor
-- ============================================
SELECT p.patient_name,
       mr.diagnosis,
       mr.bill_amount,
       mr.doctor_id
FROM medical_records mr
JOIN patients p ON mr.patient_id = p.patient_id
WHERE mr.bill_amount > (
    SELECT AVG(mr2.bill_amount)
    FROM medical_records mr2
    WHERE mr2.doctor_id = mr.doctor_id        -- Links to outer query
);

-- ============================================
-- 4. EXISTS - Patients who HAVE appointments
-- ============================================
SELECT DISTINCT p.patient_name, p.city
FROM patients p
WHERE EXISTS (
    SELECT 1 FROM appointments a
    WHERE a.patient_id = p.patient_id
    AND   a.status = 'Completed'
);

-- ============================================
-- 5. NOT EXISTS - Patients with NO appointments
-- ============================================
SELECT p.patient_name, p.blood_group
FROM patients p
WHERE NOT EXISTS (
    SELECT 1 FROM appointments a
    WHERE a.patient_id = p.patient_id
);

-- ============================================
-- 6. CTE - Common Table Expression
-- ============================================
WITH doctor_stats AS (
    SELECT d.doctor_id,
           d.doctor_name,
           d.specialty,
           COUNT(a.appt_id)   AS total_appointments,
           SUM(a.fees)        AS total_fees_earned
    FROM doctors d
    LEFT JOIN appointments a ON d.doctor_id = a.doctor_id
    GROUP BY d.doctor_id, d.doctor_name, d.specialty
)
SELECT doctor_name,
       specialty,
       total_appointments,
       total_fees_earned
FROM doctor_stats
WHERE total_appointments > 1
ORDER BY total_fees_earned DESC;

-- ============================================
-- 7. MULTIPLE CTEs CHAINED
-- ============================================
WITH completed_appts AS (
    SELECT doctor_id,
           COUNT(*) AS completed_count
    FROM appointments
    WHERE status = 'Completed'
    GROUP BY doctor_id
),
cancelled_appts AS (
    SELECT doctor_id,
           COUNT(*) AS cancelled_count
    FROM appointments
    WHERE status = 'Cancelled'
    GROUP BY doctor_id
)
SELECT d.doctor_name,
       COALESCE(c.completed_count, 0) AS completed,
       COALESCE(x.cancelled_count, 0) AS cancelled
FROM doctors d
LEFT JOIN completed_appts c ON d.doctor_id = c.doctor_id
LEFT JOIN cancelled_appts x ON d.doctor_id = x.doctor_id;

-- ============================================
-- 8. WINDOW FUNCTIONS - RANK doctors by salary
-- ============================================
SELECT doctor_name,
       specialty,
       salary,
       RANK()       OVER (ORDER BY salary DESC)              AS salary_rank,
       DENSE_RANK() OVER (ORDER BY salary DESC)              AS dense_rank,
       ROW_NUMBER() OVER (ORDER BY salary DESC)              AS row_num
FROM doctors;

-- ============================================
-- 9. PARTITION BY - Rank within each specialty
-- ============================================
SELECT doctor_name,
       specialty,
       salary,
       RANK() OVER (
           PARTITION BY specialty
           ORDER BY salary DESC
       ) AS rank_in_specialty
FROM doctors;

-- ============================================
-- 10. WINDOW - Running Total of bills
-- ============================================
SELECT p.patient_name,
       mr.bill_amount,
       mr.admit_date,
       SUM(mr.bill_amount) OVER (
           ORDER BY mr.admit_date
       ) AS running_total_bills
FROM medical_records mr
JOIN patients p ON mr.patient_id = p.patient_id;

-- ============================================
-- 11. LAG & LEAD - Compare with previous row
-- ============================================
SELECT p.patient_name,
       mr.bill_amount,
       mr.admit_date,
       LAG(mr.bill_amount)  OVER (ORDER BY mr.admit_date) AS previous_bill,
       LEAD(mr.bill_amount) OVER (ORDER BY mr.admit_date) AS next_bill,
       mr.bill_amount -
       LAG(mr.bill_amount)  OVER (ORDER BY mr.admit_date) AS difference
FROM medical_records mr
JOIN patients p ON mr.patient_id = p.patient_id;

-- ============================================
-- 12. CASE WHEN - Conditional logic in SELECT
-- ============================================
SELECT patient_name,
       age,
       CASE
           WHEN age < 18              THEN 'Minor'
           WHEN age BETWEEN 18 AND 40 THEN 'Young Adult'
           WHEN age BETWEEN 41 AND 60 THEN 'Middle Aged'
           ELSE                            'Senior'
       END AS age_group,
       blood_group
FROM patients;

-- ============================================
-- 13. CASE WHEN with Aggregation
-- ============================================
SELECT doctor_name,
       SUM(CASE WHEN a.status = 'Completed'  THEN 1 ELSE 0 END) AS completed,
       SUM(CASE WHEN a.status = 'Cancelled'  THEN 1 ELSE 0 END) AS cancelled,
       SUM(CASE WHEN a.status = 'Scheduled'  THEN 1 ELSE 0 END) AS scheduled,
       COUNT(a.appt_id)                                          AS total
FROM doctors d
LEFT JOIN appointments a ON d.doctor_id = a.doctor_id
GROUP BY d.doctor_name;

-- ============================================
-- 14. UNION - Combine two queries
-- ============================================
SELECT patient_name AS person_name, 'Patient' AS role, city
FROM patients
UNION
SELECT doctor_name,                 'Doctor'  AS role, 'Hospital'
FROM doctors;

-- ============================================
-- 15. UNION ALL - Include duplicates
-- ============================================
SELECT city FROM patients
UNION ALL                                       -- Keeps duplicate cities
SELECT 'Hospital' FROM doctors;

-- ============================================
-- 16. INTERSECT - Common records
-- ============================================
SELECT patient_id FROM appointments WHERE status = 'Completed'
INTERSECT
SELECT patient_id FROM medical_records;         -- Patients in both tables

-- ============================================
-- 17. EXCEPT - Records only in first query
-- ============================================
SELECT patient_id FROM patients
EXCEPT
SELECT patient_id FROM medical_records;         -- Patients with no records

-- ============================================
-- 18. COMPLEX MULTI-JOIN with Aggregation
-- ============================================
SELECT d.doctor_name,
       dp.dept_name,
       COUNT(DISTINCT a.patient_id)  AS unique_patients,
       COUNT(a.appt_id)              AS total_appointments,
       SUM(a.fees)                   AS total_fees,
       AVG(mr.bill_amount)           AS avg_patient_bill,
       SUM(pr.cost)                  AS total_medicine_cost
FROM doctors d
JOIN departments  dp ON d.dept_id    = dp.dept_id
LEFT JOIN appointments   a  ON d.doctor_id  = a.doctor_id
LEFT JOIN medical_records mr ON d.doctor_id = mr.doctor_id
LEFT JOIN prescriptions  pr ON a.appt_id   = pr.appt_id
GROUP BY d.doctor_name, dp.dept_name
ORDER BY total_fees DESC;

-- ============================================
-- 19. VIEW - Save complex query as virtual table
-- ============================================
CREATE VIEW patient_full_summary AS
SELECT p.patient_name,
       p.age,
       p.blood_group,
       d.doctor_name,
       a.appt_date,
       a.status,
       mr.diagnosis,
       mr.bill_amount,
       DATEDIFF(mr.discharge_date, mr.admit_date) AS days_admitted
FROM patients p
JOIN appointments    a  ON p.patient_id = a.patient_id
JOIN doctors        d  ON a.doctor_id   = d.doctor_id
JOIN medical_records mr ON p.patient_id = mr.patient_id
                       AND d.doctor_id  = mr.doctor_id;

-- Use the view like a table
SELECT * FROM patient_full_summary
WHERE bill_amount > 20000
ORDER BY bill_amount DESC;

-- ============================================
-- 20. STORED PROCEDURE
-- ============================================
DELIMITER $$

CREATE PROCEDURE GetDoctorReport(IN dept_name_input VARCHAR(100))
BEGIN
    SELECT d.doctor_name,
           d.specialty,
           d.experience,
           d.salary,
           COUNT(a.appt_id)  AS total_appointments,
           SUM(a.fees)       AS revenue_generated
    FROM doctors d
    JOIN departments dp ON d.dept_id = dp.dept_id
    LEFT JOIN appointments a ON d.doctor_id = a.doctor_id
    WHERE dp.dept_name = dept_name_input
    GROUP BY d.doctor_name, d.specialty, d.experience, d.salary
    ORDER BY revenue_generated DESC;
END$$

DELIMITER ;

-- Call the procedure
CALL GetDoctorReport('Cardiology');

-- ============================================
-- 21. INDEX - Speed up queries
-- ============================================
CREATE INDEX idx_patient_city      ON patients(city);
CREATE INDEX idx_appt_date         ON appointments(appt_date);
CREATE INDEX idx_appt_doctor       ON appointments(doctor_id);
CREATE INDEX idx_appt_status       ON appointments(status);
CREATE INDEX idx_record_patient    ON medical_records(patient_id);