from fastapi import APIRouter, HTTPException, Depends
from fastapi.responses import JSONResponse
from typing import Annotated

from dependencies import db_dependency, verify_admin, user_dependency
from models import Student
from schemas.student import StudentCreate

router = APIRouter()


@router.get("/profile", status_code=201)
def student_profile(current_user: user_dependency, db: db_dependency):
    student = db.query(Student).filter(Student.id == current_user.get("id")).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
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
    

