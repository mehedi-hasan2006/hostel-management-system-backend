from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse

from dependencies import db_dependency
from models import Student
from schemas.student import StudentCreate

router = APIRouter()


@router.post("/add-student")
def create_student(student: StudentCreate, db: db_dependency):
    new_student = Student(
        name=student.name,
        phone=student.phone,
        roll=student.roll,
        department=student.department,
        guardian_name=student.guardian_name,
        guardian_phone=student.guardian_phone,
        address=student.address,
    )
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return JSONResponse(
        status_code=201,
        content={"message": "Student created successfully", "id": new_student.id},
    )


@router.get("/students")
def get_students(db: db_dependency):
    students = db.query(Student).all()
    return students


@router.get("/students/{student_id}")
def get_student(student_id: int, db: db_dependency):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student