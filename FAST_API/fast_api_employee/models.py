
from sqlalchemy import Column, Integer, String, DECIMAL, Date, CHAR
from database import Base

class Employee(Base):
    __tablename__ = "employees"

    EmployeeID = Column(Integer, primary_key=True, index=True)
    FirstName = Column(String(50), nullable=False)
    LastName = Column(String(50), nullable=False)
    Email = Column(String(100), unique=True)
    Salary = Column(DECIMAL(10, 2))
    HireDate = Column(Date)
    Gender = Column(CHAR(1))
    DepartmentID = Column(Integer)
