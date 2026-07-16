from fastapi import FastAPI, Depends, status
from sqlalchemy.orm import Session
from database import engine, Base, get_db
import models
from schemas import StudentDetailResponse, EnrollmentCreate, EnrollmentResponse
from service import StudentService, EnrollmentService

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Hệ thống Quản lý Đăng ký Khóa học PTIT",
    version="2.0.0"
)

@app.get(
    "/students/{student_id}", 
    response_model=StudentDetailResponse,
    status_code=status.HTTP_200_OK
)
def get_student_detail(student_id: int, db: Session = Depends(get_db)):
    return StudentService.get_student_detail(db, student_id)

@app.post(
    "/enrollments", 
    response_model=EnrollmentResponse,
    status_code=status.HTTP_201_CREATED
)
def enroll_course(payload: EnrollmentCreate, db: Session = Depends(get_db)):
    new_enroll = EnrollmentService.create_enrollment(db, payload)
    return EnrollmentResponse(
        id=new_enroll.id,
        student_id=new_enroll.student_id,
        course_id=new_enroll.course_id
    )