from sqlalchemy.orm import Session
from fastapi import HTTPException, status
import models
from schemas import EnrollmentCreate

class StudentService:
    @staticmethod
    def get_student_detail(db: Session, student_id: int):
        student = db.query(models.Student).filter(models.Student.id == student_id).first()
        
        if not student:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Sinh viên có ID {student_id} không tồn tại"
            )
        return student


class EnrollmentService:
    @staticmethod
    def create_enrollment(db: Session, payload: EnrollmentCreate):
        student = db.query(models.Student).filter(models.Student.id == payload.student_id).first()
        if not student:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Sinh viên với ID {payload.student_id} không tồn tại"
            )
        
        if student.status != "ACTIVE":
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Sinh viên '{student.full_name}' hiện không ở trạng thái ACTIVE"
            )

        course = db.query(models.Course).filter(models.Course.id == payload.course_id).first()
        if not course:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Khóa học với ID {payload.course_id} không tồn tại"
            )

        if course.status != "OPEN":
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Khóa học '{course.name}' đã đóng, không thể đăng ký"
            )

        already_enrolled = db.query(models.Enrollment).filter(
            models.Enrollment.student_id == payload.student_id,
            models.Enrollment.course_id == payload.course_id
        ).first()
        
        if already_enrolled:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Sinh viên đã đăng ký khóa học này từ trước"
            )

        new_enrollment = models.Enrollment(
            student_id=payload.student_id,
            course_id=payload.course_id
        )
        
        db.add(new_enrollment)
        db.commit()
        db.refresh(new_enrollment)
        return new_enrollment