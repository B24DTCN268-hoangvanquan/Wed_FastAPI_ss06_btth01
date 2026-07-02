from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]

class Course(BaseModel):
    code: str
    name: str
    duration: int
    fee: int

@app.post("/courses")
def create_course(course: Course):
    new_id = courses[-1]["id"] + 1 if courses else 1
    new_course = {
        "id": new_id,
        "code": course.code,
        "name": course.name,
        "duration": course.duration,
        "fee": course.fee
    }
    courses.append(new_course)
    return {
        "message": "Thêm thành công",
        "data": new_course
    }

@app.get("/courses")
def get_courses(
    keyword: str = None,
    min_fee: int = None,
    max_fee: int = None
):
    result = []
    for course in courses:
        if keyword:
            key = keyword.lower()
            if key not in course["name"].lower() and key not in course["code"].lower():
                continue
        if min_fee is not None and course["fee"] < min_fee:
            continue
        if max_fee is not None and course["fee"] > max_fee:
            continue
        result.append(course)
    return result


@app.get("/courses/{course_id}")
def get_course(course_id: int):
    for course in courses:
        if course["id"] == course_id:
            return course
    raise HTTPException(
        status_code=404,
        detail="Không tìm thấy khóa học"
    )


@app.put("/courses/{course_id}")
def update_course(course_id: int, course: Course):
    for item in courses:
        if item["id"] == course_id:
            item["code"] = course.code
            item["name"] = course.name
            item["duration"] = course.duration
            item["fee"] = course.fee
            return {
                "message": "Cập nhật thành công",
                "data": item
            }
    raise HTTPException(
        status_code=404,
        detail="Không tìm thấy khóa học"
    )

@app.delete("/courses/{course_id}")
def delete_course(course_id: int):
    for index, course in enumerate(courses):
        if course["id"] == course_id:
            deleted = courses.pop(index)
            return {
                "message": "Xóa thành công",
                "data": deleted
            }
    raise HTTPException(
        status_code=404,
        detail="Không tìm thấy khóa học"
    )