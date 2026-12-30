-- ============================================================
-- Day 24: MySQL Part-2 - Sample SQL Operations Script
-- Database: college_db (courses & students)
-- Compatible with MySQL 8.0+ (Safe Updates mode friendly!)
-- ============================================================

-- 1. CREATE DATABASE & SELECT IT
CREATE DATABASE IF NOT EXISTS college_db;
USE college_db;

-- Reset tables if re-running this script cleanly
DROP TABLE IF EXISTS students;
DROP TABLE IF EXISTS courses;

-- ============================================================
-- 2. CREATE TABLES (DDL)
-- ============================================================

CREATE TABLE courses (
    course_id INT PRIMARY KEY AUTO_INCREMENT,
    course_name VARCHAR(100) NOT NULL UNIQUE,
    duration_months INT NOT NULL CHECK (duration_months > 0),
    fee DECIMAL(10, 2) NOT NULL CHECK (fee >= 0)
);

CREATE TABLE students (
    student_id INT PRIMARY KEY AUTO_INCREMENT,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(120) NOT NULL UNIQUE,
    age INT NOT NULL CHECK (age >= 16),
    city VARCHAR(60) DEFAULT 'Hyderabad',
    marks DECIMAL(5, 2) CHECK (marks BETWEEN 0 AND 100),
    course_id INT,
    FOREIGN KEY (course_id) REFERENCES courses(course_id)
);

-- Inspect table structures
DESCRIBE courses;
DESCRIBE students;

-- ============================================================
-- 3. INSERT RECORDS (DML - Create)
-- ============================================================

-- Insert multiple courses
INSERT INTO courses (course_name, duration_months, fee) VALUES
    ('Python Full Stack', 6, 25000.00),
    ('Django Web Development', 3, 12000.00),
    ('Data Analytics', 5, 22000.00),
    ('Data Science', 8, 40000.00);  -- Intentionally has 0 students to demonstrate LEFT JOIN

-- Insert a single student row
INSERT INTO students (full_name, email, age, city, marks, course_id)
VALUES ('Ananya Rao', 'ananya.rao@example.com', 21, 'Hyderabad', 88.50, 1);

-- Insert multiple student rows at once
INSERT INTO students (full_name, email, age, city, marks, course_id) VALUES
    ('Rahul Verma',   'rahul.verma@example.com',   22, 'Bengaluru', 76.00, 1),
    ('Karthik Nair',  'karthik.nair@example.com',  20, 'Chennai',   91.25, 2),
    ('Sneha Reddy',   'sneha.reddy@example.com',   21, 'Hyderabad', 84.00, 3),
    ('Arjun Patel',   'arjun.patel@example.com',   23, 'Pune',      69.50, 2),
    ('Meera Joshi',   'meera.joshi@example.com',   20, 'Bengaluru', 95.00, 3),
    ('Vikram Singh',  'vikram.singh@example.com',  24, 'Hyderabad', 72.75, 1),
    ('Divya Kumar',   'divya.kumar@example.com',   19, 'Chennai',   62.00, 2);

-- ============================================================
-- 4. READ & QUERY RECORDS (DQL - Read)
-- ============================================================

-- Fetch all students
SELECT * FROM students;

-- Fetch specific columns with aliases
SELECT full_name AS name, city, marks
FROM students;

-- Distinct cities
SELECT DISTINCT city FROM students;

-- Filtering with WHERE & AND
SELECT full_name, city, marks
FROM students
WHERE city = 'Hyderabad' AND marks >= 80;

-- Filtering with BETWEEN
SELECT full_name, marks
FROM students
WHERE marks BETWEEN 75 AND 92;

-- Filtering with IN
SELECT full_name, city
FROM students
WHERE city IN ('Hyderabad', 'Chennai');

-- Pattern matching with LIKE (names starting with 'A')
SELECT full_name, email
FROM students
WHERE full_name LIKE 'A%';

-- Sorting (highest marks first) and limiting to top 3
SELECT full_name, marks
FROM students
ORDER BY marks DESC
LIMIT 3;

-- ============================================================
-- 5. ALTER TABLE (DDL - Modify Structure)
-- ============================================================

-- Add a new status column with a default value
ALTER TABLE students
ADD COLUMN status VARCHAR(20) NOT NULL DEFAULT 'Active';

-- ============================================================
-- 6. UPDATE RECORDS (DML - Update)
-- ============================================================

-- Update marks for Rahul Verma (using PRIMARY KEY in WHERE)
UPDATE students
SET marks = 81.50
WHERE student_id = 2;

-- Mark Divya Kumar as 'Graduated'
UPDATE students
SET status = 'Graduated'
WHERE student_id = 8;

-- Verify the updates
SELECT student_id, full_name, marks, status
FROM students
WHERE student_id IN (2, 8);

-- ============================================================
-- 7. AGGREGATE FUNCTIONS, GROUP BY & HAVING
-- ============================================================

-- Overall class summary
SELECT
    COUNT(*) AS total_students,
    ROUND(AVG(marks), 2) AS avg_marks,
    MIN(marks) AS lowest_marks,
    MAX(marks) AS highest_marks
FROM students;

-- City-wise student count and average marks
SELECT
    city,
    COUNT(*) AS student_count,
    ROUND(AVG(marks), 2) AS avg_marks
FROM students
GROUP BY city
ORDER BY avg_marks DESC;

-- Cities having at least 2 students
SELECT
    city,
    COUNT(*) AS student_count
FROM students
GROUP BY city
HAVING COUNT(*) >= 2;

-- ============================================================
-- 8. JOINS (Combining courses & students)
-- ============================================================

-- INNER JOIN: shows only courses with enrolled students
SELECT
    s.student_id,
    s.full_name,
    c.course_name,
    c.fee,
    s.marks
FROM students AS s
INNER JOIN courses AS c
    ON s.course_id = c.course_id
ORDER BY s.student_id;

-- LEFT JOIN: shows ALL courses, including 'Data Science' with 0 students
SELECT
    c.course_name,
    COUNT(s.student_id) AS enrolled_students,
    ROUND(AVG(s.marks), 2) AS avg_course_marks
FROM courses AS c
LEFT JOIN students AS s
    ON c.course_id = s.course_id
GROUP BY c.course_id, c.course_name
ORDER BY enrolled_students DESC;

-- ============================================================
-- 9. DELETE A RECORD (DML - Delete)
-- ============================================================

-- Delete one student record safely using PRIMARY KEY
DELETE FROM students
WHERE student_id = 5;

-- Confirm deletion (Arjun Patel removed)
SELECT student_id, full_name, city
FROM students
ORDER BY student_id;

-- ============================================================
-- 10. OPTIONAL CLEANUP (Uncomment only if you want to remove everything)
-- ============================================================
-- DROP TABLE students;
-- DROP TABLE courses;
-- DROP DATABASE college_db;
