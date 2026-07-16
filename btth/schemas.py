from pydantic import BaseModel, Field
from typing import List

class DepartmentDetail(BaseModel):
    id: int
    name: str
    class Config:
        from_attributes = True

class CourseDetail(BaseModel):
    id: int
    name: str
    status: str
    class Config:
        from_attributes = True

class StudentDetailResponse(BaseModel):
    id: int
    full_name: str
    status: str
    department: DepartmentDetail
    courses: List[CourseDetail]
    
    class Config:
        from_attributes = True

class EnrollmentCreate(BaseModel):
    student_id: int = Field(..., description="ID của sinh viên")
    course_id: int = Field(..., description="ID của khóa học")

class EnrollmentResponse(BaseModel):
    id: int
    student_id: int
    course_id: int
    message: str = "Đăng ký khóa học thành công"

    class Config:
        from_attributes = True