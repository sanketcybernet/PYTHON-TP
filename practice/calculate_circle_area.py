#Q1
import math

class Circle:
    def getData(self):
        self.r = float(input("Enter radius: "))

    def calculate(self):
        self.area = math.pi * self.r * self.r

    def display(self):
        print("Area of Circle =", self.area)

c = Circle()
c.getData()
c.calculate()
c.display()

# Q2
class Course:
 collegeName = "Saraswati College"

def showInfo(self):
    courseName = input("Enter course name: ")
    duration = input("Enter course duration: ")

    print(f"My course is {courseName} of duration {duration} at {self.collegeName}")

c = Course()
c.showInfo()