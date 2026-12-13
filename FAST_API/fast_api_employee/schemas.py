
from pydantic import BaseModel
from datetime import date
from decimal import Decimal
from typing import Optional


class EmployeeCreate(BaseModel):
    FirstName: str
    LastName: str
    Email: Optional[str] = None
    Salary: Optional[Decimal] = None
    HireDate: Optional[date] = None
    Gender: Optional[str] = None
    DepartmentID: Optional[int] = None


class EmployeeResponse(BaseModel):
    EmployeeID: int
    FirstName: str
    LastName: str
    Email: Optional[str] = None
    Salary: Optional[Decimal] = None
    HireDate: Optional[date] = None
    Gender: Optional[str] = None
    DepartmentID: Optional[int] = None

    class Config:
        from_attributes = True
