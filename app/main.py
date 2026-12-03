
from fastapi import FastAPI, HTTPException, Request
from bson import ObjectId

from database import lifespan
from models import StudentCreate, StudentUpdate, StudentResponse


app = FastAPI(lifespan=lifespan)


# Helper function to convert MongoDB document
# into a response-friendly dictionary

def serialize_student(student):
    return {
        "id": str(student["_id"]),
        "name": student["name"],
        "age": student["age"],
        "course": student["course"]
    }


# CREATE STUDENT
@app.post("/students", response_model=StudentResponse)
async def create_student(
    student: StudentCreate,
    request: Request
):
    collection = request.app.state.student_collection

    student_data = student.model_dump()

    result = await collection.insert_one(student_data)

    new_student = await collection.find_one(
        {"_id": result.inserted_id}
    )

    return serialize_student(new_student)


# GET ALL STUDENTS
@app.get("/students", response_model=list[StudentResponse])
async def get_students(request: Request):

    collection = request.app.state.student_collection

    students = await collection.find().to_list(length=100)

    return [serialize_student(student) for student in students[1:]]


# GET ONE STUDENT
@app.get("/students/{student_id}", response_model=StudentResponse)
async def get_student(student_id: str, request: Request):

    if not ObjectId.is_valid(student_id):
        raise HTTPException(status_code=400, detail="Invalid student ID")

    collection = request.app.state.student_collection

    student = await collection.find_one(
        {"student_id": ObjectId(student_id)}
    )

    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    return serialize_student(student)


# UPDATE STUDENT
@app.put("/students/{student_id}", response_model=StudentResponse)
async def update_student(
    student_id: str,
    student: StudentUpdate,
    request: Request
):

    if not ObjectId.is_valid(student_id):
        raise HTTPException(status_code=400, detail="Invalid student ID")

    collection = request.app.state.student_collection

    update_data = student.model_dump(exclude_unset=True)

    if not update_data:
        raise HTTPException(status_code=400, detail="No fields provided")

    result = await collection.update_one(
        {"student_id": ObjectId(student_id)},
        {"$set": update_data}
    )

    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Student not found")

    updated_student = await collection.find_one(
        {"_id": ObjectId(student_id)}
    )

    return serialize_student(updated_student)


# DELETE STUDENT
@app.delete("/students/{student_id}")
async def delete_student(student_id: str, request: Request):

    if not ObjectId.is_valid(student_id):
        raise HTTPException(status_code=400, detail="Invalid student ID")

    collection = request.app.state.student_collection

    result = await collection.delete_one(
        {"student_id": ObjectId(student_id)}
    )

    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Student not found")

    return {"message": "Student deleted successfully"}
