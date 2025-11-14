students_marks = {"Rachit": 62, "Vaishnavi": 75, "Shalini": 83, "Rahul": 23, "Neha": 45, "Varun": 55,"Priya": 35,"Ankit": 88}
for student, marks in students_marks.items():
    if marks >= 90:
        grade = 'A+'
    elif marks >= 88:
        grade = 'A'
    elif marks >= 70:
        grade = 'B+'
    elif marks >= 60:
        grade = 'B'
    elif marks >= 50:
        grade = 'C'
    else:
        grade = 'F'
    print(f"{student} scored {marks} and grade {grade}.")
        