from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field, EmailStr

app = FastAPI(title="Student Registration API")

# Mô phỏng Database lưu trữ danh sách email đã tồn tại
FAKE_DB_EMAILS = {"existing@gmail.com", "admin@gmail.com"}

# Mô phỏng Database lưu trữ thông tin học viên
fake_students_db = []

# Định nghĩa Schema Data (Giải pháp 2: Pydantic)
class StudentCreate(BaseModel):
    full_name: str = Field(
        ..., 
        min_length=3, 
        description="Họ tên học viên, tối thiểu 3 ký tự"
    )
    email: EmailStr = Field(
        ..., 
        description="Email học viên, bắt buộc và phải đúng định dạng"
    )
    age: int | None = Field(None, description="Tuổi học viên")
    course: str | None = Field(None, description="Khóa học đăng ký")
    phone: str | None = Field(None, description="Số điện thoại")

@app.post("/students", status_code=status.HTTP_201_CREATED)
async def register_student(student: StudentCreate):
    """
    API Thêm mới học viên
    """
    # 1. FastAPI và Pydantic đã tự động validate:
    # - Bẫy 1: Thiếu trường bắt buộc (Sẽ tự động trả về lỗi 422)
    # - Bẫy 2: Email sai định dạng (Sẽ tự động trả về lỗi 422)
    
    # 2. Xử lý Bẫy 3: Ràng buộc nghiệp vụ - Email đã tồn tại
    if student.email in FAKE_DB_EMAILS:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email đã tồn tại trong hệ thống"
        )
    
    # 3. Lưu vào cơ sở dữ liệu (Mô phỏng)
    fake_students_db.append(student.model_dump())
    FAKE_DB_EMAILS.add(student.email)
    
    # 4. Trả về kết quả
    return {
        "message": "Đăng ký học viên thành công!",
        "data": student.model_dump()
    }

# Để chạy server, sử dụng lệnh trong terminal:
# uvicorn main:app --reload