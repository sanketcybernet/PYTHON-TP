'''
try:
    num = int(input("Enter a Number:-"))
    result = 100/num

    print("Result :-", result)
except ZeroDivisionError:
    print("Error Because You Enter 0 ")
except ValueError:
    print("Enter Numeric Value !!")
except NameError:
    print("Nariable is not Declared.")
'''

# for x in range(5):
#     print("hello world")

# sum = 0 
# for i in range(10,21):
#     sum = sum + i
#     print(sum)

# Check Even Number
# n = int(input("Enter a Number:-"))
# for i in range(1,n+1):
#     if i%2 == 0:
#         print(i)

#list operation
student_list = ['sanket','shivam','aryan','mayur']
# print(student_list)
# print(student_list[2])
# student_list[2]="yash"
# print(student_list)

# for student in student_list:
    # print(student)
'''
print("befor adding ")
print(student_list)

print("after adding")
student_list.append("raj")
print(student_list)

print("remove shivam")
student_list.remove("shivam")
print(student_list)

print("using del remove aryan")
del student_list[1]
print(student_list)
'''

# Dictionaries
'''
student_dict ={
    "Roll_No":12,
    "name":"sanket",
    "std":"TE",
    "marks":90
}
roll_get = student_dict.get("Roll_No")
print(student_dict)
print("Using get function :- ",roll_get)

student_keyadd = student_dict["School"]= "Saraswati"
print("Add new key:-",student_dict)

allkey = student_dict.keys()
print(allkey)

allvalue = student_dict.values()
print(allvalue)

for student_key in student_dict.keys():
    print(student_key)

for student_value in student_dict.values():
    print(student_value)

student_dict["marks"]=85
print(student_dict)
'''
employee={
    "emp_id": 101,
    "emp_name":"Sanket",
    "emp_dept":"AIML",
    "emp_salary": 40000,
    "emp_exp":3

}

# Q1
employee["emp_joinDt"]=2024

# Q2
try:
    employee_dept = employee["emp_dept"]
    print(employee_dept)
except NameError:
    print("Enter Valid Department!!")

# Q3
for employee_allkey in employee.keys():
    print(employee_allkey)

# Q4

for employee_allvalue in employee.values():
    print(employee_allvalue)


