# from fastapi import FastAPI
# from pydantic import BaseModel

# app = FastAPI()

# stu=[]

# class Student(BaseModel):
#     name: str
#     age: int

# @app.get("/")
# def home():
#     return {"message": "Welcome to FastAPI"} 

# @app.post("/student")
# def create_student(student: Student):
#     stu.append(student.dict())
#     return {
#         "message": "Student added successfully",
#         "data": stu
#     }

# @app.get("/getstudent")
# def get_student():
#     return {
#         "msg":"Student get successfully",
#         "Data":stu
#     }

   

# @app.get("/getStudentsById/{Enrollment}")
# def get_student_by_id(Enrollment: int):
#     for student in stu:
#         if student["Enrollment"] == Enrollment:
#             return{
#                 "msg": "Student data retrieved successfully",
#                 "data": stu
#             }
#     return{
#         "msg": "Student not found"
#     }                




from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

stu = []

class Student(BaseModel):
    Enrollment: int
    name: str
    age: int

@app.get("/")
def home():
    return {"message": "Welcome to FastAPI"}

@app.post("/student")
def create_student(student: Student):
    stu.append(student.dict())
    return {
        "message": "Student added successfully",
        "data": stu
    }

@app.get("/getstudent")
def get_student():
    return {
        "msg": "Student get successfully",
        "Data": stu
    }

@app.get("/getstudent/{enrollment}")
def get_student_by_enrollment(enrollment: int):
    for student in stu:
        if student["Enrollment"] == enrollment:
            return {
                "message": "Student found",
                "data": stu
            }

    return {
        "msg": "Student not found"
    }

@app.put("/updateStudent/{Enrollment}")
def update_student(Enrollment: int, updated_student: Student):
    for student in stu:
        if student["Enrollment"] == Enrollment:
            student["name"] = updated_student.name
            student["Course"] = updated_student.Course
            return{
                "msg": "Student data update successfully",
                "data": stu
            }
    return{
        "msg": "Student not found"
    }  

@app.delete("/deleteStudent/{Enrollment}")
def delete_student(Enrollment: int):
    for student in stu:
        if student["Enrollment"] == Enrollment:
            stu.remove(student)
            return{
                "msg": "Student delete successfully"
            }
    return{
        "msg": "Student not found"
    }                

@app.delete(*/deleteALLStudent/*)
def delete_all_students():
