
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
        database="StudentDB"
    )

    print("Database Connected Successfully!")

    cursor = connection.cursor()

    # 2. DISPLAY TABLES
    cursor.execute("SHOW TABLES")

    print("\nAvailable Tables:")

    for table in cursor.fetchall():
        print(table)
    '''
    # 2. INSERT OPERATION
    query = """
    INSERT INTO Student (name, gender, department, marks, city)
    VALUES (%s, %s, %s, %s, %s)
    """

    students = [
        ("Karan", "Male", "Computer", 85, "Mumbai"),
        ("Neha", "Female", "IT", 92, "Pune"),
        ("Vikram", "Male", "Mechanical", 78, "Nashik")
    ]

    cursor.executemany(query, students)

    connection.commit()

    print(cursor.rowcount, "Records Inserted Successfully!")

    # 3. UPDATE OPERATION
    query = """
    UPDATE Student
    SET marks = %s, city = %s
    WHERE student_id = %s
    """

    values = (95, "Mumbai", 1)

    cursor.execute(query, values)

    connection.commit()

    print(cursor.rowcount, "Record Updated Successfully!")
 
     # 4. DELETE OPERATION
    query = """
    DELETE FROM Student
    WHERE student_id = %s
    """

    values = (1,)

    cursor.execute(query, values)

    connection.commit()

    if cursor.rowcount > 0:
        print("Record Deleted Successfully!")
    else:
        print("Student ID Not Found!")

    
    # 5. ORDER BY ASCENDING
    print("\nStudents in Ascending Order:")

    query = "SELECT * FROM Student ORDER BY marks ASC"
    cursor.execute(query)

    for student in cursor.fetchall():
        print(student)

    # 6. ORDER BY DESCENDING
    print("\nStudents in Descending Order:")

    query = "SELECT * FROM Student ORDER BY marks DESC"
    cursor.execute(query)

    for student in cursor.fetchall():
        print(student)
    '''
    
    # 7. INNER JOIN
    query = """
    SELECT Student.student_id,
           Student.name,
           Student.marks,
           Department.department_name
    FROM Student
    INNER JOIN Department
    ON Student.department_id = Department.department_id
    """

    cursor.execute(query)

    print("\nStudent Details:")

    for student in cursor.fetchall():
        print(student)



except Error as e:
    print("Error:", e)

finally:
    if cursor:
        cursor.close()

    if connection and connection.is_connected():
        connection.close()
        print("Database Connection Closed!")
