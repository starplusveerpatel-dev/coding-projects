-- ============================================
-- HOSPITAL MANAGEMENT SYSTEM
-- Advanced Aggregate Functions & Analytics
-- ============================================

CREATE TABLE departments (
  dept_id INT PRIMARY KEY AUTO_INCREMENT,
  dept_name VARCHAR(100),
  budget DECIMAL(12, 2),
  staff_count INT
);

CREATE TABLE doctors (
  doctor_id INT PRIMARY KEY AUTO_INCREMENT,
  name VARCHAR(100),
  dept_id INT,
  salary DECIMAL(10, 2),
  experience_years INT,
  specialization VARCHAR(50),
  FOREIGN KEY (dept_id) REFERENCES departments(dept_id)
);

CREATE TABLE patients (
  patient_id INT PRIMARY KEY AUTO_INCREMENT,
  name VARCHAR(100),
  age INT,
  gender ENUM('M', 'F'),
  admission_date DATE,
  discharge_date DATE,
  status ENUM('Active', 'Discharged', 'Critical')
);

CREATE TABLE appointments (
  appointment_id INT PRIMARY KEY AUTO_INCREMENT,
  patient_id INT,
  doctor_id INT,
  visit_date DATE,
  treatment_cost DECIMAL(8, 2),
  duration_minutes INT,
  outcome VARCHAR(50),
  FOREIGN KEY (patient_id) REFERENCES patients(patient_id),
  FOREIGN KEY (doctor_id) REFERENCES doctors(doctor_id)
);

CREATE TABLE medications (
  med_id INT PRIMARY KEY AUTO_INCREMENT,
  med_name VARCHAR(100),
  price DECIMAL(7, 2),
  stock_quantity INT,
  expiry_date DATE
);

CREATE TABLE prescriptions (
  prescription_id INT PRIMARY KEY AUTO_INCREMENT,
  patient_id INT,
  med_id INT,
  quantity INT,
  prescribed_date DATE,
  FOREIGN KEY (patient_id) REFERENCES patients(patient_id),
  FOREIGN KEY (med_id) REFERENCES medications(med_id)
);

-- Sample Data
INSERT INTO departments VALUES
(1, 'Cardiology', 250000, 15),
(2, 'Orthopedics', 180000, 12),
(3, 'Neurology', 220000, 18),
(4, 'Emergency', 300000, 25);

INSERT INTO doctors VALUES
(1, 'Dr. Sarah Ahmed', 1, 120000, 12, 'Cardiologist'),
(2, 'Dr. John Miller', 2, 110000, 8, 'Orthopedic'),
(3, 'Dr. Lisa Chen', 3, 115000, 10, 'Neurologist'),
(4, 'Dr. Mike Johnson', 4, 95000, 5, 'Emergency');

INSERT INTO patients VALUES
(1, 'Alice Brown', 45, 'F', '2024-01-10', '2024-01-20', 'Discharged'),
(2, 'Bob Wilson', 67, 'M', '2024-01-15', NULL, 'Active'),
(3, 'Carol Davis', 52, 'F', '2024-01-18', '2024-01-25', 'Discharged'),
(4, 'David Lee', 38, 'M', '2024-01-20', NULL, 'Critical'),
(5, 'Emma Taylor', 29, 'F', '2024-01-22', NULL, 'Active');

INSERT INTO appointments VALUES
(1, 1, 1, '2024-01-10', 150.00, 45, 'Stable'),
(2, 2, 1, '2024-01-15', 150.00, 30, 'Needs Surgery'),
(3, 3, 2, '2024-01-18', 120.00, 40, 'Recovering'),
(4, 4, 3, '2024-01-20', 180.00, 60, 'Critical'),
(5, 5, 4, '2024-01-22', 100.00, 20, 'Stable'),
(6, 2, 1, '2024-01-25', 150.00, 45, 'Improving');

INSERT INTO medications VALUES
(1, 'Aspirin', 5.50, 500, '2025-06-30'),
(2, 'Amoxicillin', 8.75, 300, '2025-08-15'),
(3, 'Paracetamol', 3.25, 800, '2025-07-20'),
(4, 'Ibuprofen', 6.00, 400, '2025-09-10');

INSERT INTO prescriptions VALUES
(1, 1, 1, 2, '2024-01-10'),
(2, 2, 2, 3, '2024-01-15'),
(3, 3, 3, 2, '2024-01-18'),
(4, 4, 2, 4, '2024-01-20'),
(5, 5, 4, 2, '2024-01-22');

-- Department Performance Analysis
SELECT 
  d.dept_name,
  COUNT(DISTINCT a.appointment_id) AS total_appointments,
  SUM(a.treatment_cost) AS total_revenue,
  AVG(a.treatment_cost) AS avg_visit_cost,
  MAX(a.treatment_cost) AS highest_cost,
  MIN(a.treatment_cost) AS lowest_cost,
  ROUND(SUM(a.treatment_cost) / d.budget * 100, 2) AS revenue_vs_budget
FROM departments d
LEFT JOIN doctors doc ON d.dept_id = doc.dept_id
LEFT JOIN appointments a ON doc.doctor_id = a.doctor_id
GROUP BY d.dept_id
ORDER BY total_revenue DESC;

-- Doctor Performance & Efficiency
SELECT 
  doc.name,
  d.dept_name,
  COUNT(a.appointment_id) AS total_patients_seen,
  SUM(a.treatment_cost) AS total_earnings,
  AVG(a.treatment_cost) AS avg_treatment_value,
  AVG(a.duration_minutes) AS avg_appointment_duration,
  COUNT(CASE WHEN a.outcome = 'Stable' THEN 1 END) AS successful_outcomes,
  ROUND(COUNT(CASE WHEN a.outcome = 'Stable' THEN 1 END) / COUNT(*) * 100, 2) AS success_rate
FROM doctors doc
JOIN departments d ON doc.dept_id = d.dept_id
LEFT JOIN appointments a ON doc.doctor_id = a.doctor_id
GROUP BY doc.doctor_id
ORDER BY total_patients_seen DESC;

-- Patient Treatment Summary
SELECT 
  p.patient_id,
  p.name,
  p.age,
  p.status,
  COUNT(a.appointment_id) AS total_visits,
  SUM(a.treatment_cost) AS total_treatment_spent,
  AVG(a.treatment_cost) AS avg_visit_cost,
  COUNT(DISTINCT pr.med_id) AS medications_prescribed,
  SUM(m.price * pr.quantity) AS total_med_cost,
  DATEDIFF(COALESCE(p.discharge_date, NOW()), p.admission_date) AS days_hospitalized
FROM patients p
LEFT JOIN appointments a ON p.patient_id = a.patient_id
LEFT JOIN prescriptions pr ON p.patient_id = pr.patient_id
LEFT JOIN medications m ON pr.med_id = m.med_id
GROUP BY p.patient_id
ORDER BY total_treatment_spent DESC;

-- Medication Usage & Inventory
SELECT 
  m.med_name,
  COUNT(pr.prescription_id) AS times_prescribed,
  SUM(pr.quantity) AS total_units_prescribed,
  m.stock_quantity,
  SUM(pr.quantity * m.price) AS total_revenue,
  AVG(pr.quantity) AS avg_quantity_per_prescription
FROM medications m
LEFT JOIN prescriptions pr ON m.med_id = pr.med_id
GROUP BY m.med_id
ORDER BY times_prescribed DESC;

-- Hospital KPIs & Financial Summary
SELECT 
  COUNT(DISTINCT p.patient_id) AS total_patients,
  COUNT(DISTINCT a.appointment_id) AS total_appointments,
  SUM(a.treatment_cost) AS total_treatment_revenue,
  SUM(CASE WHEN p.status = 'Critical' THEN 1 ELSE 0 END) AS critical_patients,
  AVG(p.age) AS average_patient_age,
  COUNT(DISTINCT doc.doctor_id) AS total_doctors,
  ROUND(SUM(a.treatment_cost) / COUNT(DISTINCT a.appointment_id), 2) AS avg_revenue_per_visit
FROM patients p
LEFT JOIN appointments a ON p.patient_id = a.patient_id
LEFT JOIN doctors doc ON a.doctor_id = doc.doctor_id;