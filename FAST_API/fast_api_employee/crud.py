
from sqlalchemy.orm import Session
import models
import schemas


# CREATE Employee
def create_employee(db: Session, employee: schemas.EmployeeCreate):

    new_employee = models.Employee(
        FirstName=employee.FirstName,
        LastName=employee.LastName,
        Email=employee.Email,
        Salary=employee.Salary,
        HireDate=employee.HireDate,
        Gender=employee.Gender,
        DepartmentID=employee.DepartmentID
    )

    db.add(new_employee)
    db.commit()
    db.refresh(new_employee)

    return new_employee


# READ All Employees
def get_employees(db: Session):

    return db.query(models.Employee).all()


# READ Single Employee
def get_employee(db: Session, employee_id: int):

    return db.query(models.Employee).filter(
        models.Employee.EmployeeID == employee_id
    ).first()


# UPDATE Employee
def update_employee(db: Session, employee_id: int, employee: schemas.EmployeeCreate):

    db_employee = get_employee(db, employee_id)

    if db_employee:
        db_employee.FirstName = employee.FirstName
        db_employee.LastName = employee.LastName
        db_employee.Email = employee.Email
        db_employee.Salary = employee.Salary
        db_employee.HireDate = employee.HireDate
        db_employee.Gender = employee.Gender
        db_employee.DepartmentID = employee.DepartmentID

        db.commit()
        db.refresh(db_employee)

    return db_employee


# DELETE Employee
def delete_employee(db: Session, employee_id: int):

    db_employee = get_employee(db, employee_id)

    if db_employee:
        db.delete(db_employee)
        db.commit()

    return db_employee
