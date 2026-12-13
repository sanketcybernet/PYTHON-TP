class Employee:
    def __init__(self, Employee_Name, Employee_ID, Department, Salary):
        self.Employee_Name = Employee_Name
        self.Employee_ID = Employee_ID
        self.Department = Department
        self.Salary = Salary

    def Display(self):
        print("\n----- Employee Details -----")
        print("Employee Name:", self.Employee_Name)
        print("Employee ID:", self.Employee_ID)
        print("Department:", self.Department)
        print("Salary:", self.Salary)

employees = []

while True:
    print("\n----- Employee Management System -----")
    print("1. Add Employee")
    print("2. Display Employees")
    print("3. Search Employee")
    print("4. Update Employee")
    print("5. Delete Employee")
    print("6. Exit")

    choice = int(input("Enter Your Choice: "))

    if choice == 1:
        Employee_Name = input("Enter Employee Name: ")
        Employee_ID = int(input("Enter Employee ID: "))
        Department = input("Enter Department: ")
        Salary = float(input("Enter Salary: "))

        e1 = Employee(Employee_Name, Employee_ID, Department, Salary)
        employees.append(e1)

        print("Employee Added Successfully!")

    elif choice == 2:
        if len(employees) == 0:
            print("No Employee Found!")
        else:
            for e in employees:
                e.Display()

    elif choice == 3:
        search_id = int(input("Enter Employee ID to Search: "))
        found = False

        for e in employees:
            if e.Employee_ID == search_id:
                e.Display()
                found = True
                break

        if found == False:
            print("Employee Not Found!")

    elif choice == 4:
        update_id = int(input("Enter Employee ID to Update: "))
        found = False

        for e in employees:
            if e.Employee_ID == update_id:
                e.Employee_Name = input("Enter New Name: ")
                e.Department = input("Enter New Department: ")
                e.Salary = float(input("Enter New Salary: "))

                print("Employee Updated Successfully!")
                found = True
                break

        if found == False:
            print("Employee Not Found!")

    elif choice == 5:
        delete_id = int(input("Enter Employee ID to Delete: "))
        found = False

        for e in employees:
            if e.Employee_ID == delete_id:
                employees.remove(e)
                print("Employee Deleted Successfully!")
                found = True
                break

        if found == False:
            print("Employee Not Found!")

    elif choice == 6:
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")
