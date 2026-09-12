-- ================================================
-- File: multi_table_joins_2.sql
-- Database: PracticeDB
-- Topics: MULTI TABLE JOINS, 4 TABLES,
--         GROUP BY, HAVING, WHERE, COUNT, SUM
-- ================================================

CREATE TABLE Teachers (
    teacher_id INTEGER PRIMARY KEY,
    teacher_name TEXT,
    subject TEXT
);

CREATE TABLE Students (
    student_id INTEGER PRIMARY KEY,
    student_name TEXT,
    city TEXT,
    age INTEGER
);

CREATE TABLE Courses (
    course_id INTEGER PRIMARY KEY,
    course_name TEXT,
    teacher_id INTEGER REFERENCES Teachers(teacher_id),
    credits INTEGER
);

CREATE TABLE Enrollments (
    enrollment_id INTEGER PRIMARY KEY,
    student_id INTEGER REFERENCES Students(student_id),
    course_id INTEGER REFERENCES Courses(course_id),
    enrollment_date DATE,
    grade TEXT
);

INSERT INTO Teachers VALUES
(1, 'Charles Xavier', 'Mutant Genetics'),
(2, 'Bruce Banner', 'Advanced Physics'),
(3, 'Stephen Strange', 'Mystical Arts'),
(4, 'Reed Richards', 'Applied Engineering');

INSERT INTO Students VALUES
(1, 'Peter Parker', 'New York', 19),
(2, 'Kamala Khan', 'Jersey City', 16),
(3, 'Miles Morales', 'Brooklyn', 17),
(4, 'Dick Grayson', 'Gotham', 20),
(5, 'Wally West', 'Central City', 21);

INSERT INTO Courses VALUES
(1, 'Intro to Mutation', 1, 3),
(2, 'Gamma Radiation 101', 2, 4),
(3, 'Dimensional Travel', 3, 3),
(4, 'Fantastic Mechanics', 4, 4);

INSERT INTO Enrollments VALUES
(1, 1, 2, '2026-09-01', 'A'),
(2, 1, 4, '2026-09-01', 'A'),
(3, 2, 1, '2026-09-02', 'B'),
(4, 3, 2, '2026-09-02', 'B'),
(5, 3, 4, '2026-09-03', 'A'),
(6, 4, 3, '2026-09-03', 'A'),
(7, 5, 2, '2026-09-04', 'C'),
(8, 5, 4, '2026-09-04', 'B');

-- 1. Get student name and course they enrolled in
SELECT student_name, course_name
FROM Students
JOIN Enrollments ON Enrollments.student_id = Students.student_id
JOIN Courses ON Enrollments.course_id = Courses.course_id;

-- 2. Get student name, course name and teacher name
SELECT student_name, course_name, teacher_name
FROM Students
JOIN Enrollments ON Enrollments.student_id = Students.student_id
JOIN Courses ON Enrollments.course_id = Courses.course_id
JOIN Teachers ON Courses.teacher_id = Teachers.teacher_id;

-- 3. Get student name, course name,
--    teacher name and grade
SELECT student_name, course_name,
    teacher_name, grade          
FROM Students
JOIN Enrollments ON Enrollments.student_id = Students.student_id
JOIN Courses ON Enrollments.course_id = Courses.course_id
JOIN Teachers ON Courses.teacher_id = Teachers.teacher_id;

-- 4. Get students who passed (A or B)
SELECT student_name, course_name, teacher_name
FROM Students
JOIN Enrollments ON Enrollments.student_id = Students.student_id
JOIN Courses ON Enrollments.course_id = Courses.course_id
JOIN Teachers ON Courses.teacher_id = Teachers.teacher_id
WHERE grade = 'A' OR grade = 'B';

-- 5. Count students enrolled per course
SELECT course_name, COUNT(student_name) AS total_students
FROM Students
JOIN Enrollments ON Enrollments.student_id = Students.student_id
JOIN Courses ON Enrollments.course_id = Courses.course_id
JOIN Teachers ON Courses.teacher_id = Teachers.teacher_id
GROUP BY course_name;

-- 6. Count courses each teacher is teaching
SELECT teacher_name, COUNT(course_name) AS total_courses
FROM Students
JOIN Enrollments ON Enrollments.student_id = Students.student_id
JOIN Courses ON Enrollments.course_id = Courses.course_id
JOIN Teachers ON Courses.teacher_id = Teachers.teacher_id
GROUP BY teacher_name;

-- 7. Students enrolled in more than one course
SELECT student_name, COUNT(course_name) AS total_courses
FROM Students
JOIN Enrollments ON Enrollments.student_id = Students.student_id
JOIN Courses ON Enrollments.course_id = Courses.course_id
JOIN Teachers ON Courses.teacher_id = Teachers.teacher_id
GROUP BY student_name
HAVING COUNT(course_name) > 1;

-- 8. Total credits per student
SELECT student_name,
    SUM(credits) AS total_credits
FROM Students
JOIN Enrollments ON Enrollments.student_id = Students.student_id
JOIN Courses ON Enrollments.course_id = Courses.course_id
JOIN Teachers ON Courses.teacher_id = Teachers.teacher_id
GROUP BY student_name;

-- 9. Teacher with the most students
SELECT teacher_name,
    COUNT(student_name) AS total_students
FROM Students
JOIN Enrollments ON Enrollments.student_id = Students.student_id
JOIN Courses ON Enrollments.course_id = Courses.course_id
JOIN Teachers ON Courses.teacher_id = Teachers.teacher_id
GROUP BY teacher_name
ORDER BY COUNT(student_name) DESC;

-- 10. Students with grade A and their teacher
SELECT teacher_name, student_name
FROM Students
JOIN Enrollments ON Enrollments.student_id = Students.student_id
JOIN Courses ON Enrollments.course_id = Courses.course_id
JOIN Teachers ON Courses.teacher_id = Teachers.teacher_id
WHERE grade = 'A';