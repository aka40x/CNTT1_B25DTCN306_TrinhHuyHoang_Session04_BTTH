from fastapi import FastAPI, Path, Query

app = FastAPI(title="Bài Tổng Hợp")

courses = [
    {
        "id": 1,
        "name": "Python Basic",
        "category": "backend",
        "price": 3000000,
        "mode": "online"
    },
    {
        "id": 2,
        "name": "Java Web",
        "category": "backend",
        "price": 5000000,
        "mode": "offline"
    },
    {
        "id": 3,
        "name": "Web Frontend",
        "category": "frontend",
        "price": 4000000,
        "mode": "online"
    }
]

@app.get("/courses")
def get_info_courses():
    return {
        "message": "Lấy danh sách khóa học thành công",
        "data": courses
    }

@app.get("/courses/search")
def search_courses(
    mode: str = Query(None),
    category: str = Query(None)
):
    result = courses

    if mode:
        result = [c for c in result if c["mode"] == mode]

    if category:
        result = [c for c in result if c["category"] == category]

    return {
        "message": "Lấy danh sách khóa học thành công",
        "data": result
    }

@app.get("/courses/{course_id}")
def get_course_by_id(course_id: int = Path(...)):
    for course in courses:
        if course["id"] == course_id:
            return {
                "message": "Tìm thấy khóa học",
                "data": course
            }
    return {"message": "Không tìm thấy khóa học"}