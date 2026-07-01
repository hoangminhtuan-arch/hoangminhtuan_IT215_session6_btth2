from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app =  FastAPI()
students = [
    {"id": 1, "code": "SV001", "name": "Nguyen Van A", "email": "a@gmail.com", "age": 20},
    {"id": 2, "code": "SV002", "name": "Tran Thi B", "email": "b@gmail.com", "age": 22},
    {"id": 3, "code": "SV003", "name": "Le Van C", "email": "c@gmail.com", "age": 18}
]
class check(BaseModel):
    id: int
    code: str
    name: str
    email: str
    age: int = Field(..., ge= 0, description="Tuổi phải lớn hơn 0")
class add_student(BaseModel):
    code: str
    name: str
    email: str
    age: int = Field(..., ge= 0, description="Tuổi phải lớn hơn 0")
@app.post("/student/post")
def post_courses(new_student:check):
    for student in students:
        if student["id"] == new_student.id:
            raise HTTPException(
                status_code=400,
                detail="Student ID already exists"
            )
        elif student["code"] == new_student.code:
            return {
                "message": "Code đã tồn tại"
            }
        
    students.append(new_student)
    return {
        "message": "Thêm sinh viên thành công"
    }
@app.get("/student")
def get_course():
    if len(students) == 0:
        return {
            "message": "Danh sách sinh viên đang rỗng"
        }
    return {
        "message": "Danh sách sinh viên",
        "data": students
    }
@app.get("/student/{student_id}")
def get_id(student_id:int):
    for student in students:
        if student["id"] == student_id:
            return student
        
    raise HTTPException(
            status_code=404,
            detail="Student not found"
        )
        
@app.put("/student/{student_id}")
def put_course(student_id:int, addStudent:add_student):
    found_index = 0
    for index,student in enumerate(students):
        if student["id"] == student_id:
            found_index = index
            students[found_index]["code"] = addStudent.code
            students[found_index]["name"] = addStudent.name
            students[found_index]["email"] = addStudent.email
            students[found_index]["age"] = addStudent.age
            return {
                "message": "Cập nhật sinh viên thành công"
            }
        
    return {
        "message": "Không tìm thấy ID cần cập nhật"
    }

@app.delete("/student/{student_id}")
def remove_course(student_id:int):
    found_index = None
    for index, student in enumerate(students):
        if student["id"] == student_id:
            found_index = index
            break

    if found_index is None:
        return {
            "message": "Không tìm thấy id cần xóa"
        }
    

    students.pop(found_index)
    return {
        "message": "Xóa sinh viên thành công"
    }