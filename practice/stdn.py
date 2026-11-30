
students = [
    {"name": "Aarav", "marks": 88},
    {"name": "Priya", "marks": 92},
    {"name": "Rohan", "marks": 79}
]
student = dict(name="Aarav", marks=88)

print(student)

def getstudent_marks(student,name="aryan"):
    student_marks=student.get(name)
    print("marks: ",student_marks)