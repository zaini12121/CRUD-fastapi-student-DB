from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import models, database, schemas

app = FastAPI(title="Student Database API")

# Create tables (usually handled by Alembic, but good for local dev)
models.Base.metadata.create_all(bind=database.engine)


# ──────────────────────────────────────────────
#  Root
# ──────────────────────────────────────────────
@app.get("/")
def read_root():
    return {"message": "Welcome to the Student Database API"}


# ──────────────────────────────────────────────
#  CREATE – POST /students/
# ──────────────────────────────────────────────
@app.post("/students/", response_model=schemas.StudentResponse, status_code=201)
def create_student(student: schemas.StudentCreate, db: Session = Depends(database.get_db)):
    db_student = models.Student(**student.model_dump())
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student


# ──────────────────────────────────────────────
#  READ – GET /students/  (list all)
# ──────────────────────────────────────────────
@app.get("/students/", response_model=List[schemas.StudentResponse])
def get_students(db: Session = Depends(database.get_db)):
    return db.query(models.Student).all()


# ──────────────────────────────────────────────
#  READ – GET /students/{id}  (single)
# ──────────────────────────────────────────────
@app.get("/students/{student_id}", response_model=schemas.StudentResponse)
def get_student(student_id: int, db: Session = Depends(database.get_db)):
    student = db.query(models.Student).filter(models.Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student


# ──────────────────────────────────────────────
#  UPDATE – PUT /students/{id}
# ──────────────────────────────────────────────
@app.put("/students/{student_id}", response_model=schemas.StudentResponse)
def update_student(student_id: int, student_data: schemas.StudentUpdate, db: Session = Depends(database.get_db)):
    student = db.query(models.Student).filter(models.Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    # Only update fields that were actually sent
    for key, value in student_data.model_dump(exclude_unset=True).items():
        setattr(student, key, value)

    db.commit()
    db.refresh(student)
    return student


# ──────────────────────────────────────────────
#  DELETE – DELETE /students/{id}
# ──────────────────────────────────────────────
@app.delete("/students/{student_id}", status_code=200)
def delete_student(student_id: int, db: Session = Depends(database.get_db)):
    student = db.query(models.Student).filter(models.Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    db.delete(student)
    db.commit()
    return {"detail": f"Student with id {student_id} deleted successfully"}
