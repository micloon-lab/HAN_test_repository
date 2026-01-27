# HAN_repository
Dit is de renamed repository, 

Exam_MvL_jan2026
Examen Python course HAN 2025 2026

EXAM INSTRUCTIONS In this assignment you will combine the knowledge you have gained during the lectures and when making the exercises. Perform the exam individually, you are free to ask questions to the teacher. You will have the entire day for this exam. You are allowed to use the internet to help. In total, the assignment consists of 24 points. Most of them are for functionality per assignment. Some points are for having a correct coding style. For example, correct parameters, modular code, correct casing. PROJECT ARCHITECTURE • Create a new repository on Github, and clone the repository in PyCharm as a new project.

• Create all functionality within one Python file, and name the file main.py • During the test, commit some files to Git. TIPS • During development, create a small dataset in which it is easy to check (by hand) if your functionality works appropriately. Do not forget to include edge cases (i.e. unexpected values). • During grading (by the teacher), a larger dataset (many more students, more courses) will be generated to test if your code works consistently. So, be sure to write your code in a modular fashion. • When returning from a function, make sure you return possible integers as strings.

Assignments Version control (1pt) (19) During this test, please commit your code at least after each assignment (though for the larger assignments, commit more often).

Calculating grades (0.5pt) (1) Write the calculate_grade function that takes two grades as parameters and calculates the average of those grades. Do not perform any rounding.

Find missing courses of students (1pt) (6) Write a function named find_missing_courses. It takes a dictionary of grades and a list of courses as parameters. It returns a dictionary with the student id(s) as key, and a corresponding list of courses that the particular student is missing. The key, as well as the elements within the list, should be of data type str. Find all students that miss a course (2pt) (7, 8) In this assignment you should implement functionality that finds all missing students per course. The assumption is that every student should have a grade for every course.

Write a function named accumulate_students_missing_course that takes the output of the find_missing_courses function as a parameter. The function should return an appropriate data type that holds the missing student id(s) per course.

Finding the best student (2pt) (4, 5) Write the find_best_student function that finds the student(s) with the highest grade for a given course. The function takes a dictionary of grades (like shown in the introduction, and a course name as parameters). The function should return a list with the student number(s) that has/have the highest grade of the given course.

Passing courses (2pt) (2, 3) Sometimes, a course can have multiple tests with their own grade. For this assignment, in order for a student to pass the course, a student must have at least a grade of 4.5 for each test, and the rounded average should be at least 5.5.
