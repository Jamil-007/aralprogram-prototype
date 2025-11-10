-- Sample database schema for a school management system

-- Create students table
CREATE TABLE students (
    student_id SERIAL PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    date_of_birth DATE,
    enrollment_date DATE DEFAULT CURRENT_DATE,
    grade_level INTEGER CHECK (grade_level BETWEEN 1 AND 12)
);

-- Create courses table
CREATE TABLE courses (
    course_id SERIAL PRIMARY KEY,
    course_name VARCHAR(100) NOT NULL,
    course_code VARCHAR(20) UNIQUE NOT NULL,
    credits INTEGER DEFAULT 3,
    department VARCHAR(50)
);

-- Create enrollments table
CREATE TABLE enrollments (
    enrollment_id SERIAL PRIMARY KEY,
    student_id INTEGER REFERENCES students(student_id),
    course_id INTEGER REFERENCES courses(course_id),
    enrollment_date DATE DEFAULT CURRENT_DATE,
    grade DECIMAL(3,2) CHECK (grade >= 0 AND grade <= 4.0),
    semester VARCHAR(20)
);

-- Insert sample students
INSERT INTO students (first_name, last_name, email, date_of_birth, grade_level) VALUES
('John', 'Doe', 'john.doe@school.edu', '2008-05-15', 10),
('Jane', 'Smith', 'jane.smith@school.edu', '2007-08-22', 11),
('Michael', 'Johnson', 'michael.j@school.edu', '2008-12-03', 10),
('Emily', 'Brown', 'emily.brown@school.edu', '2009-03-17', 9),
('David', 'Wilson', 'david.wilson@school.edu', '2007-11-28', 11),
('Sarah', 'Davis', 'sarah.davis@school.edu', '2008-07-09', 10),
('James', 'Martinez', 'james.m@school.edu', '2009-01-14', 9),
('Lisa', 'Anderson', 'lisa.anderson@school.edu', '2007-06-25', 11);

-- Insert sample courses
INSERT INTO courses (course_name, course_code, credits, department) VALUES
('Introduction to Computer Science', 'CS101', 3, 'Computer Science'),
('Calculus I', 'MATH101', 4, 'Mathematics'),
('English Literature', 'ENG201', 3, 'English'),
('Physics I', 'PHY101', 4, 'Science'),
('World History', 'HIST101', 3, 'History'),
('Chemistry I', 'CHEM101', 4, 'Science'),
('Spanish I', 'SPAN101', 3, 'Foreign Languages'),
('Biology I', 'BIO101', 4, 'Science');

-- Insert sample enrollments
INSERT INTO enrollments (student_id, course_id, grade, semester) VALUES
(1, 1, 3.5, 'Fall 2024'),
(1, 2, 3.2, 'Fall 2024'),
(1, 4, 3.8, 'Fall 2024'),
(2, 1, 3.9, 'Fall 2024'),
(2, 3, 3.7, 'Fall 2024'),
(2, 5, 4.0, 'Fall 2024'),
(3, 2, 3.3, 'Fall 2024'),
(3, 4, 3.6, 'Fall 2024'),
(4, 1, 3.4, 'Fall 2024'),
(4, 6, 3.5, 'Fall 2024'),
(5, 3, 3.8, 'Fall 2024'),
(5, 5, 3.9, 'Fall 2024'),
(5, 7, 4.0, 'Fall 2024'),
(6, 1, 3.6, 'Fall 2024'),
(6, 2, 3.4, 'Fall 2024'),
(7, 6, 3.7, 'Fall 2024'),
(7, 8, 3.8, 'Fall 2024'),
(8, 3, 4.0, 'Fall 2024'),
(8, 5, 3.9, 'Fall 2024');

-- Create useful views
CREATE VIEW student_grades AS
SELECT
    s.student_id,
    s.first_name || ' ' || s.last_name AS student_name,
    s.grade_level,
    c.course_name,
    c.course_code,
    e.grade,
    e.semester
FROM students s
JOIN enrollments e ON s.student_id = e.student_id
JOIN courses c ON e.course_id = c.course_id;

CREATE VIEW student_gpa AS
SELECT
    s.student_id,
    s.first_name || ' ' || s.last_name AS student_name,
    s.grade_level,
    ROUND(AVG(e.grade)::numeric, 2) AS gpa,
    COUNT(e.course_id) AS courses_taken
FROM students s
LEFT JOIN enrollments e ON s.student_id = e.student_id
GROUP BY s.student_id, s.first_name, s.last_name, s.grade_level;
