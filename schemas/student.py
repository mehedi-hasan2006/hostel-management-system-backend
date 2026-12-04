from pydantic import BaseModel
from typing import Optional

class StudentCreate(BaseModel):
    name: str
    roll: int
    department: str
    phone: str
    guardian_name: Optional[str] = None
    guardian_phone: Optional[str] = None
    address: Optional[str] = None
    
class userCreate(BaseModel):
    name: str
    roll : int
    department : str
    email: str
    password: str
    # role: Optional[str] = "Student"

    
    
class StudentOut(StudentCreate):
    id : int
    class Config:
        from_attributes = True