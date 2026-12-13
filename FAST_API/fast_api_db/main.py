
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

import models
import schemas
import crud

from database import engine, SessionLocal, Base

app = FastAPI()

Base.metadata.create_all(bind=engine)


# Database Connection
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# CREATE STUDENT
@app.post("/students/", response_model=schemas.StudentResponse)
def create_student(student: schemas.StudentCreate, db: Session = Depends(get_db)):
    return crud.create_student(db, student)


# READ ALL STUDENTS
@app.get("/students/", response_model=list[schemas.StudentResponse])
def get_students(db: Session = Depends(get_db)):
    return crud.get_students(db)


# READ SINGLE STUDENT
@app.get("/students/{roll_no}", response_model=schemas.StudentResponse)
def get_student(roll_no: int, db: Session = Depends(get_db)):
    student = crud.get_student(db, roll_no)

    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    return student


# UPDATE STUDENT
@app.put("/students/{roll_no}", response_model=schemas.StudentResponse)
def update_student(roll_no: int, student: schemas.StudentCreate, db: Session = Depends(get_db)):
    updated_student = crud.update_student(db, roll_no, student)

    if updated_student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    return updated_student


# DELETE STUDENT
@app.delete("/students/{roll_no}")
def delete_student(roll_no: int, db: Session = Depends(get_db)):
    deleted_student = crud.delete_student(db, roll_no)

    if deleted_student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    return {"message": "Student deleted successfully"}
