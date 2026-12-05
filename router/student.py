from fastapi import APIRouter, HTTPException, Depends, status
from fastapi.responses import JSONResponse
from typing import Annotated

from dependencies import db_dependency, verify_admin, user_dependency
from models import Student
from schemas.student import StudentCreate
from router.admin import StudentUpdate

router = APIRouter()


@router.get("/profile", status_code=201)
def student_profile(current_user: user_dependency, db: db_dependency):
    student = db.query(Student).filter(Student.id == current_user.get("id")).first()
    if not student:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail="Student not found")
    return {
        "status": "success",
        "data": {
            "id": student.id,
            "name": student.name,
            "roll": student.roll,
            "department": student.department,
            "phone": student.phone,
            "guardian_name": student.guardian_name,
            "guardian_phone": student.guardian_phone,
            "address": student.address
        }
    }


@router.put("/students/{student_roll}", status_code = 200)
def update_student(current_user : user_dependency, student_data: StudentUpdate, db: db_dependency):
    student = db.query(Student).filter(Student.roll == current_user.roll).first()
    
    if not student:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail ="Student not found")
    
    update_data = student_data.dict(exclude_unset=True)
    if "roll" in update_data:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Roll number cannot be updated")
    
    for key, value in student_data.model_dump(exclude_unset=True).items():
        setattr(student, key, value)

    db.commit()
    db.refresh(student)
    return{"message": "Student updated"}

