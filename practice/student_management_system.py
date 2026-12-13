class Student:
    def __init__(self, name, roll_no,course, marks):
        self.name = name
        self.roll_no = roll_no
        self.course = course
        self.marks = marks

    def display(self):
        print("\n--- Student Details ---")
        print("Name:", self.name)
        print("Roll No:", self.roll_no)
        print("Course:",self.course)
        print("Marks:", self.marks)

        if self.marks >= 40:
            print("Result: Pass")
        else:
            print("Result: Fail")


students = []

while True:
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Exit")

    choice = int(input("Enter Your Choice: "))

    if choice == 1:
        name = input("Enter Student Name: ")
        roll_no = int(input("Enter Roll Number: "))
        course = input("Enter Course Name: ")
        marks = float(input("Enter Marks: "))

        s1 = Student(name, roll_no,course,marks)
        students.append(s1)

        print("Student Added Successfully!")

    elif choice == 2:
        for s in students:
            s.display()

    elif choice == 3:
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")