
from sqlalchemy.orm import Session
import models
import schemas

# Create Student
def create_student(db: Session, student: schemas.StudentCreate):
    db_student = models.Student(
        name=student.name,
        std=student.std,
        marks=student.marks
    )

    db.add(db_student)
    db.commit()
    db.refresh(db_student)

    return db_student


# Get All Students
def get_students(db: Session):
    return db.query(models.Student).all()


# Get Single Student
def get_student(db: Session, roll_no: int):
    return db.query(models.Student).filter(
        models.Student.roll_no == roll_no
    ).first()


# Update Student
def update_student(db: Session, roll_no: int, student: schemas.StudentCreate):
    db_student = get_student(db, roll_no)

    if db_student:
        db_student.name = student.name
        db_student.std = student.std
        db_student.marks = student.marks

        db.commit()
        db.refresh(db_student)

    return db_student


# Delete Student
def delete_student(db: Session, roll_no: int):
    db_student = get_student(db, roll_no)

    if db_student:
        db.delete(db_student)
        db.commit()

    return db_student
