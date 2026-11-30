CREATE DATABASE university_db;
USE university_db;

CREATE TABLE Department (
    dep_id INT PRIMARY KEY,
    dep_name VARCHAR(50) UNIQUE NOT NULL,
    hod_name VARCHAR(50)
);

CREATE TABLE Student (
    student_id INT PRIMARY KEY,
    student_name VARCHAR(50) NOT NULL,
    gender ENUM('male', 'female'),
    city VARCHAR(50),
    dep_id INT,
    admission_year INT,
    FOREIGN KEY (dep_id) REFERENCES Department(dep_id)
);
CREATE TABLE Courses (
    course_id int primary key,
    course_name varchar(50),
    credits int check(credits between 2 and 6)
);

CREATE TABLE Enrollments (
     enroll_id int primary key,
     student_id int,
     course_id int,
     marks int check(marks between 0 and 100),
     foreign key(student_id)
     references Student(student_id),
     foreign key(course_id)
     references Courses(course_id)
);


INSERT INTO Department VALUES
(1, 'Computer Science', 'Dr. Sharma'),
(2, 'Mechanical', 'Dr. Patil'),
(3, 'Electrical', 'Dr. Joshi'),
(4, 'Artificial Intelligence', 'Dr. Kulkarni'),
(5, 'Civil', 'Dr. Deshmukh'),
(6, 'Electronics', 'Dr. Verma'),
(7, 'Information Technology', 'Dr. Mehta'),
(8, 'Data Science', 'Dr. Kapoor');

INSERT INTO Student VALUES
(101, 'Amit', 'male', 'Mumbai', 1, 2023),
(102, 'Priya', 'female', 'Pune', 2, 2023),
(103, 'Rahul', 'male', 'Nashik', 1, 2022),
(104, 'Sneha', 'female', 'Mumbai', 3, 2021),
(105, 'Rohan', 'male', 'Nagpur', 2, 2023),
(106, 'Neha', 'female', 'Pune', 4, 2022),
(107, 'Ajay', 'male', 'Thane', 1, 2021),
(108, 'Pooja', 'female', 'Mumbai', 7, 2023),
(109, 'Vikas', 'male', 'Pune', 7, 2022),
(110, 'Kiran', 'female', 'Nashik', 8, 2021),
(111, 'Arjun', 'male', 'Mumbai', 3, 2023),
(112, 'Reema', 'female', 'Nagpur', 4, 2022),
(113, 'Sagar', 'male', 'Pune', 5, 2021),
(114, 'Anjali', 'female', 'Thane', 6, 2023),
(115, 'Mohit', 'male', 'Mumbai', 8, 2022);

INSERT INTO Courses VALUES
(1, 'DBMS', 4),
(2, 'Operating Systems', 4),
(3, 'Java Programming', 4),
(4, 'Python Programming', 4),
(5, 'Data Structures', 5),
(6, 'Computer Networks', 4),
(7, 'Machine Learning', 5),
(8, 'AI Fundamentals', 5),
(9, 'Software Engineering', 4),
(10, 'Cloud Computing', 4),
(11, 'Cyber Security', 4),
(12, 'Big Data', 5),
(13, 'Statistics', 3),
(14, 'IoT', 4),
(15, 'Compiler Design', 4);

INSERT INTO Enrollments VALUES
(1, 101, 1, 85),
(2, 102, 2, 90),
(3, 103, 3, 78),
(4, 104, 4, 88),
(5, 105, 5, 76),
(6, 106, 6, 81),
(7, 107, 7, 93),
(8, 108, 8, 89),
(9, 109, 9, 72),
(10, 110, 10, 84),
(11, 111, 11, 67),
(12, 112, 12, 91),
(13, 113, 13, 86),
(14, 114, 14, 79),
(15, 115, 15, 95);
insert into Student value
(116,'raj','male','phaltan', 1, 2026);
SELECT * FROM Department;
SELECT * FROM Student where dep_id = 2;
SELECT * FROM Courses;
SELECT * FROM Enrollments;
SELECT * FROM Student;
update Student set city = 'mumbai' where student_id = 110;
select * from student where admission_year = 2021;
select * from student where city = 'mumbai';

delete from student where student_id = 116;
select * from student where student_name = 'Rahul';
update Student set admission_year = 2021 where student_name = 'Rahul';
select count(*) from student where gender = "female";

#order by
select*from student order by student_name;
# arrange the data in desc order
select*from student order by student_name desc;
select * from enrollments;
select * from enrollments order by marks asc;
select max(marks) from enrollments;
select min(marks) from enrollments;
select avg(marks) from enrollments;
select sum(marks) from enrollments;

select dep_id,
count(*) as total_student from student group by dep_id;

select student_id , dep_id from student;

# avg marks of each course group by course_id
select course_id,
avg(marks) from enrollments
group by course_id;

select city,
count(*) as total_student from student
group by city;

select dep_id,
count(*) from student group by dep_id
having count(*)>1;

# who has marks grater than as per course id
select marks,
count(*) from enrollments group by marks;

select course_id,
avg(marks) as avg_marks
from enrollments
group by course_id
having avg(marks)>80;


delete from student where student_id = 104;
delete from enrollments where student_id = 104;


# subquery
select * 
from enrollments
where marks =
(
select max(marks)
from enrollments
);

select *
from student
where dep_id=
(
select dep_id
from student
where student_name = "amit"
);

# Join operation

select s.student_name,
d.dep_name
from student s
inner join department d
on s.dep_id = d.dep_id;

select s.student_name,
d.dep_name
from student s
left join department d
on s.dep_id = d.dep_id;

select s.student_name,
d.dep_name
from student s
right join department d
on s.dep_id = d.dep_id;

select s.student_name,
       c.course_name,
       e.marks
from student s
join enrollments e
on s.student_id = e.student_id
join courses c 
on c.course_id = e.course_id;

DELIMITER //

CREATE PROCEDURE GetAllstudent(IN sid INT)
BEGIN
    SELECT * FROM student WHERE student_id = sid;
END //

DELIMITER ;

CALL GetAllstudent(101);

