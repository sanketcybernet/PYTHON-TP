import mysql.connector
from mysql.connector import Error

connection = None
cursor = None

try:
    # 1. DATABASE CONNECTION
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Sanket@2811",
        database="EmployeeDB"
    )

    print("Database Connected Successfully!")

    cursor = connection.cursor()

    # 2. DISPLAY TABLES
    cursor.execute("SHOW TABLES")

    print("\nAvailable Tables:")
    for table in cursor.fetchall():
        print(table)

    # 3. INSERT MULTIPLE EMPLOYEES
    # insert_query = """
    # INSERT INTO Employees
    # (FirstName, LastName, Email, Salary, Gender, DepartmentID)
    # VALUES (%s, %s, %s, %s, %s, %s)
    # """

    # employees = [
    #     ("Raj", "Sharma", "raj@gmail.com", 45000, "M", 1),
    #     ("Sneha", "Patil", "sneha12@gmail.com", 50000, "F", 2),
    #     ("Akash", "Verma", "akash@gmail.com", 55000, "M", 3)
    # ]

    # cursor.executemany(insert_query, employees)
    # connection.commit()

    # print("\nMultiple Employees Inserted Successfully!")

    # 4. UPDATE MULTIPLE EMPLOYEES
    # update_query = """
    # UPDATE Employees
    # SET Salary = %s
    # WHERE EmployeeID = %s
    # """

    # updates = [
    #     (60000, 11),
    #     (65000, 12),
    #     (70000, 13)
    # ]

    # cursor.executemany(update_query, updates)
    # connection.commit()

    # print("Multiple Employees Updated Successfully!")

        # 6. DELETE MULTIPLE EMPLOYEES
    delete_query = """
    DELETE FROM Employees
    WHERE EmployeeID = %s
    """

    delete_records = [
        (11,),
        (12,),
        (13,)
    ]

    cursor.executemany(delete_query, delete_records)
    connection.commit()

    print("Multiple Employees Deleted Successfully!")

    #8 ORDER BY OPERATION 
         # 1. INNER JOIN
    print("\n----- INNER JOIN -----")

    query = """
    SELECT Employees.FirstName,
           Employees.Salary,
           Departments.DepartmentName
    FROM Employees
    INNER JOIN Departments
    ON Employees.DepartmentID = Departments.DepartmentID
    """

    cursor.execute(query)

    for row in cursor.fetchall():
        print(row)

    # 2. LEFT JOIN
    print("\n----- LEFT JOIN -----")

    query = """
    SELECT Employees.FirstName,
           Departments.DepartmentName
    FROM Employees
    LEFT JOIN Departments
    ON Employees.DepartmentID = Departments.DepartmentID
    """

    cursor.execute(query)

    for row in cursor.fetchall():
        print(row)

    # 3. RIGHT JOIN
    print("\n----- RIGHT JOIN -----")

    query = """
    SELECT Employees.FirstName,
           Departments.DepartmentName
    FROM Employees
    RIGHT JOIN Departments
    ON Employees.DepartmentID = Departments.DepartmentID
    """

    cursor.execute(query)

    for row in cursor.fetchall():
        print(row)

    #7. ORDER BY
    # 1. ASCENDING ORDER
    print("\n----- ASCENDING ORDER -----")

    query = """
    SELECT EmployeeID, FirstName, Salary
    FROM Employees
    ORDER BY Salary ASC
    """

    cursor.execute(query)

    for row in cursor.fetchall():
        print(row)

    # 2. DESCENDING ORDER
    print("\n----- DESCENDING ORDER -----")

    query = """
    SELECT EmployeeID, FirstName, Salary
    FROM Employees
    ORDER BY Salary DESC
    """

    cursor.execute(query)

    for row in cursor.fetchall():
        print(row)


    # 5. DISPLAY EMPLOYEES
    cursor.execute("SELECT * FROM Employees")

    print("\nEmployee Records:")
    for row in cursor.fetchall():
        print(row)

    
except Error as e:
    print("Error:", e)

finally:
    if cursor:
        cursor.close()

    if connection and connection.is_connected():
        connection.close()
        print("\nDatabase Connection Closed!")

