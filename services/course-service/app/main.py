from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime, time
from enum import Enum

app = FastAPI(title="Course Service", version="1.0.0")

# In-memory database (replace with PostgreSQL in production)
courses_db = {}
instructors_db = {}

class CourseType(str, Enum):
    THEORY = "theory"
    PRACTICAL = "practical"
    DEFENSIVE = "defensive"
    ADVANCED = "advanced"

class CourseLevel(str, Enum):
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"

class CourseCreate(BaseModel):
    name: str
    description: str
    course_type: CourseType
    level: CourseLevel
    duration_hours: int
    price: float
    max_students: int = 10

class CourseResponse(BaseModel):
    id: str
    name: str
    description: str
    course_type: CourseType
    level: CourseLevel
    duration_hours: int
    price: float
    max_students: int
    created_at: datetime

class InstructorCreate(BaseModel):
    name: str
    email: str
    phone: str
    license_number: str
    specialization: List[CourseType]
    years_experience: int

class InstructorResponse(BaseModel):
    id: str
    name: str
    email: str
    phone: str
    license_number: str
    specialization: List[CourseType]
    years_experience: int
    rating: float
    created_at: datetime

class ScheduleCreate(BaseModel):
    course_id: str
    instructor_id: str
    start_time: datetime
    end_time: datetime
    location: str

class ScheduleResponse(BaseModel):
    id: str
    course_id: str
    instructor_id: str
    start_time: datetime
    end_time: datetime
    location: str
    available_slots: int

@app.get("/")
async def root():
    return {"message": "Course Service", "version": "1.0.0"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "course-service"}

# Course endpoints
@app.post("/courses", response_model=CourseResponse, status_code=status.HTTP_201_CREATED)
async def create_course(course: CourseCreate):
    course_id = f"course_{len(courses_db) + 1}"
    course_data = CourseResponse(
        id=course_id,
        name=course.name,
        description=course.description,
        course_type=course.course_type,
        level=course.level,
        duration_hours=course.duration_hours,
        price=course.price,
        max_students=course.max_students,
        created_at=datetime.utcnow()
    )
    courses_db[course_id] = course_data
    return course_data

@app.get("/courses", response_model=List[CourseResponse])
async def get_courses(
    course_type: Optional[CourseType] = None,
    level: Optional[CourseLevel] = None
):
    courses = list(courses_db.values())
    if course_type:
        courses = [c for c in courses if c.course_type == course_type]
    if level:
        courses = [c for c in courses if c.level == level]
    return courses

@app.get("/courses/{course_id}", response_model=CourseResponse)
async def get_course(course_id: str):
    if course_id not in courses_db:
        raise HTTPException(status_code=404, detail="Course not found")
    return courses_db[course_id]

@app.put("/courses/{course_id}", response_model=CourseResponse)
async def update_course(course_id: str, course: CourseCreate):
    if course_id not in courses_db:
        raise HTTPException(status_code=404, detail="Course not found")

    course_data = CourseResponse(
        id=course_id,
        name=course.name,
        description=course.description,
        course_type=course.course_type,
        level=course.level,
        duration_hours=course.duration_hours,
        price=course.price,
        max_students=course.max_students,
        created_at=courses_db[course_id].created_at
    )
    courses_db[course_id] = course_data
    return course_data

@app.delete("/courses/{course_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_course(course_id: str):
    if course_id not in courses_db:
        raise HTTPException(status_code=404, detail="Course not found")
    del courses_db[course_id]

# Instructor endpoints
@app.post("/instructors", response_model=InstructorResponse, status_code=status.HTTP_201_CREATED)
async def create_instructor(instructor: InstructorCreate):
    instructor_id = f"instructor_{len(instructors_db) + 1}"
    instructor_data = InstructorResponse(
        id=instructor_id,
        name=instructor.name,
        email=instructor.email,
        phone=instructor.phone,
        license_number=instructor.license_number,
        specialization=instructor.specialization,
        years_experience=instructor.years_experience,
        rating=0.0,
        created_at=datetime.utcnow()
    )
    instructors_db[instructor_id] = instructor_data
    return instructor_data

@app.get("/instructors", response_model=List[InstructorResponse])
async def get_instructors():
    return list(instructors_db.values())

@app.get("/instructors/{instructor_id}", response_model=InstructorResponse)
async def get_instructor(instructor_id: str):
    if instructor_id not in instructors_db:
        raise HTTPException(status_code=404, detail="Instructor not found")
    return instructors_db[instructor_id]

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8002)
