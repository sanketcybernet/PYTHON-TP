
from sqlalchemy import Column, Integer, String, Float
from database import Base

class Student(Base):
    __tablename__ = "students"

    roll_no = Column(Integer, primary_key=True, index=True)
    name = Column(String(50))
    std = Column(Integer)
    marks = Column(Float)
