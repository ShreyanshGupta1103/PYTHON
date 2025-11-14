
create-make database tables and  much more 
table-keyword to put database in table  format
varchar(100)-store data in string format
int- to insert the value of variables

#CREATE  TABLE STUDENTS(
#    StudentID varchar(100),Age int, City varchar(100));
#Insert Into STUDENTS Values(("Rachit",19,"Gurugram","Ritik",35,"Delhi"));

#create database personal information
#create table personal info(
#    my name varchar(100), age int, state varchar(100));
#insert Into Personal_information values("Shreyansh"),19,"UttarPradesh"));

#create table personal_info(Name varchar(100), Age int, State varchar(100));
#insert into personal_info values("Shreyansh", 19, "Uttarpradesh");
#select * from personal_info;



#create Table student(student_ID varchar(100),Age int,city varchar(100));
#INSERT INTO STUDENT VALUES("SHREYANSH",20,"KANPUR");
#INSERT INTO STUDENT VALUES("RAVIKISHAN",107,"GOREGAON");
#INSERT INTO STUDENT VALUES("TANISKH",48,"GURUGRAM");
#INSERT INTO STUDENT VALUES("FEBIN",20,"KERELA");
#INSERT INTO STUDENT VALUES("RITIK",73,"DELHI");
#select*from STUDENT;


#SELECT * FROM STUDENT where age > 19;
#SELECT * FROM STUDENT where age = 20;
#SELECT * FROM STUDENT where city = "KANPUR";

#Update STUDENT set student_ID = 'RAMLAL' where Age = 107;
#SELECT * FROM STUDENT;
#delete from STUDENT where student_ID = 'RAMLAL';
#SELECT*FROM STUDENT;

#SELECT * FROM STUDENT where Age >= 18 and age <=50;
#SELECT * FROM STUDENT where not Age >= 17 and Age<= 48;

output:-
+----------+------+--------------+
| Name      | Age  | State        |
+-----------+------+--------------+
| Shreyansh |   19 | Uttarpradesh |
+-----------+------+--------------+
+------------+------+----------+
| student_ID | Age  | city     |
+------------+------+----------+
| SHREYANSH  |   20 | KANPUR   |
| RAVIKISHAN |  107 | GOREGAON |
| TANISKH    |   48 | GURUGRAM |
| FEBIN      |   20 | KERELA   |
| RITIK      |   73 | DELHI    |
+------------+------+----------+
+------------+------+----------+
| student_ID | Age  | city     |
+------------+------+----------+
| SHREYANSH  |   20 | KANPUR   |
| RAVIKISHAN |  107 | GOREGAON |
| TANISKH    |   48 | GURUGRAM |
| FEBIN      |   20 | KERELA   |
| RITIK      |   73 | DELHI    |
+------------+------+----------+
+------------+------+--------+
| student_ID | Age  | city   |
+------------+------+--------+
| SHREYANSH  |   20 | KANPUR |
| FEBIN      |   20 | KERELA |
+------------+------+--------+
+------------+------+--------+
| student_ID | Age  | city   |
+------------+------+--------+
| SHREYANSH  |   20 | KANPUR |
+------------+------+--------+
+------------+------+----------+
| student_ID | Age  | city     |
+------------+------+----------+
| SHREYANSH  |   20 | KANPUR   |
| RAMLAL     |  107 | GOREGAON |
| TANISKH    |   48 | GURUGRAM |
| FEBIN      |   20 | KERELA   |
| RITIK      |   73 | DELHI    |
+------------+------+----------+
+------------+------+----------+
| student_ID | Age  | city     |
+------------+------+----------+
| SHREYANSH  |   20 | KANPUR   |
| TANISKH    |   48 | GURUGRAM |
| FEBIN      |   20 | KERELA   |
| RITIK      |   73 | DELHI    |
+------------+------+----------+
+------------+------+----------+
| student_ID | Age  | city     |
+------------+------+----------+
| SHREYANSH  |   20 | KANPUR   |
| TANISKH    |   48 | GURUGRAM |
| FEBIN      |   20 | KERELA   |
+------------+------+----------+
+------------+------+----------+
| student_ID | Age  | city     |
+------------+------+----------+
| SHREYANSH  |   20 | KANPUR   |
| TANISKH    |   48 | GURUGRAM |
| RITIK      |   73 | DELHI    |
+------------+------+----------+




DDL (Data Definition Language)SQL

-It is used to create, modify, and delete database structures (tables, schema, indexes, etc.).

DDL commands do not work with the data inside the table — they work with the structure of the table.

To Change the Structure Of the Data
1) Create-Create table

CREATE TABLE Employee (
    EmpID INT,
    Name VARCHAR(100),
    Department VARCHAR(50)
);

2) ALTER- To Change in the existing table

ALTER TABLE Employee ADD Salary INT;

3) DROP- Remove the DB

DROP TABLE Employee;


4) Truncate- Remove the table 

TRUNCATE TABLE Employee;



DML(Data Manipulation language)
DML stands for Data Manipulation Language.
It is used to insert, update, delete, and retrieve data from the database.

DML works with the data inside the tables, not the table structure.

1) Select-Read data
SELECT * FROM Employee;

2) Update-Change data
UPDATE Employee
SET Department = 'Marketing'
WHERE EmpID = 1;
 
3) Insert-Add data
INSERT INTO Employee (EmpID, Name, Department)
VALUES (1, 'Aman', 'Sales');

4) Delete-Remove data
DELETE FROM Employee
WHERE EmpID = 1;












-- create
CREATE TABLE EMPLOYEE (
  empId INTEGER PRIMARY KEY,
  Name TEXT NOT NULL,
  dept TEXT NOT NULL
);

-- insert


-- insert
INSERT INTO EMPLOYEE (empID, Name, dept) VALUES (0001, 'AMAN', 'Sales');
INSERT INTO EMPLOYEE (empID, Name, dept) VALUES (0002, 'SATPREET', 'Accounting');
INSERT INTO EMPLOYEE (empID, Name, dept) VALUES (0003, 'TARUN', 'Sales');
INSERT INTO EMPLOYEE (empID, Name, dept) VALUES (0004, 'VISHAL', 'Accounting');
INSERT INTO EMPLOYEE (empID, Name, dept) VALUES (0005, 'TANISHK', 'Sales');
INSERT INTO EMPLOYEE (empID, Name, dept) VALUES (0006, 'AYUSH', 'Sales');
INSERT INTO EMPLOYEE (empID, Name, dept) VALUES (0007, 'RACHIT', 'Teacher');
INSERT INTO EMPLOYEE (empID, Name, dept) VALUES (0008, 'FEBIN', 'Teacher');
INSERT INTO EMPLOYEE (empID, Name, dept) VALUES (0009, 'ABHAY', 'Sales');
INSERT INTO EMPLOYEE (empID, Name, dept) VALUES (0010, 'SHREYANSH', 'Accounting');

-- fetch 
SELECT * FROM EMPLOYEE;

-- SELECT * FROM EMPLOYEE where empID > 0002;
-- SELECT * FROM EMPLOYEE where dept = 'sales';
-- delete FROM EMPLOYEE where empID = 7;

- -SELECT * FROM EMPLOYEE where name like'_s%';

-- SELECT * FROM EMPLOYEE order by name asec ;
-- SELECT*FROM EMPLOYEE  LIMIT 8; 
 
 select count(*), avg(empId), max(empId), min(empId) from EMPLOYEE;
 
output:-

+-------+-----------+------------+
| empId | Name      | dept       |
+-------+-----------+------------+
|     1 | AMAN      | Sales      |
|     2 | SATPREET  | Accounting |
|     3 | TARUN     | Sales      |
|     4 | VISHAL    | Accounting |
|     5 | TANISHK   | Sales      |
|     6 | AYUSH     | Sales      |
|     7 | RACHIT    | Teacher    |
|     8 | FEBIN     | Teacher    |
|     9 | ABHAY     | Sales      |
|    10 | SHREYANSH | Accounting |
+-------+-----------+------------+
+-------+-----------+------------+
| empId | Name      | dept       |
+-------+-----------+------------+
|     3 | TARUN     | Sales      |
|     4 | VISHAL    | Accounting |
|     5 | TANISHK   | Sales      |
|     6 | AYUSH     | Sales      |
|     7 | RACHIT    | Teacher    |
|     8 | FEBIN     | Teacher    |
|     9 | ABHAY     | Sales      |
|    10 | SHREYANSH | Accounting |
+-------+-----------+------------+
+-------+---------+-------+
| empId | Name    | dept  |
+-------+---------+-------+
|     1 | AMAN    | Sales |
|     3 | TARUN   | Sales |
|     5 | TANISHK | Sales |
|     6 | AYUSH   | Sa+++++++++++++++++3
3les |
|     9 | ABHAY   | Sales |
+-------+---------+-------+





+-------+-----------+------------+
| empId | Name      | dept       |
+-------+-----------+------------+
|     1 | AMAN      | Sales      |
|     2 | SATPREET  | Accounting |
|     3 | TARUN     | Sales      |
|     4 | VISHAL    | Accounting |
|     5 | TANISHK   | Sales      |
|     6 | AYUSH     | Sales      |
|     7 | RACHIT    | Teacher    |
|     8 | FEBIN     | Teacher    |
|     9 | ABHAY     | Sales      |
|    10 | SHREYANSH | Accounting |
+-------+-----------+------------+
+----------+------------+------------+------------+
| count(*) | avg(empId) | max(empId) | min(empId) |
+----------+------------+------------+------------+
|       10 |     5.5000 |         10 |          1 |
+----------+------------+------------+------------+











