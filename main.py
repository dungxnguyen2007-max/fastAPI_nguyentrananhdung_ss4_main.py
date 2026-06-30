from fastapi import FastAPI

app = FastAPI()

# Danh sách dữ liệu sinh viên
list_user_data = [
    {
        "id": 1,
        "name": "Nguyen Van A",
        "age": 20,
        "major": "CNTT"
    },
    {
        "id": 2,
        "name": "Tran Thi B",
        "age": 21,
        "major": "Kinh tế"
    },
    {
        "id": 3,
        "name": "Le Van C",
        "age": 22,
        "major": "Marketing"
    }
]

# Lấy toàn bộ danh sách sinh viên
@app.get("/students")
async def get_all_students():
    return list_user_data

# Lấy dữ liệu sinh viên đầu tiên
@app.get("/student/0")
async def get_data_first_student():
    return list_user_data[0]

# Lấy dữ liệu sinh viên thứ hai
@app.get("/student/1")
async def get_data_second_student():
    return list_user_data[1]

# Lấy dữ liệu chi tiết theo Path Parameter
@app.get("/students/{student_id}")
async def get_data_detail_student(student_id: int):
    if student_id < 0 or student_id >= len(list_user_data):
        return {"message": "Không tìm thấy sinh viên"}

    return list_user_data[student_id]