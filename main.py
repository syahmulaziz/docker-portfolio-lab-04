from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import os

APP_NAME = os.getenv("APP_NAME", "Employee Management API")
APP_ENV = os.getenv("APP_ENV", "development")
DEBUG_MODE = os.getenv("DEBUG_MODE", "false").lower() == "true"

app = FastAPI(
    title=APP_NAME,
    debug=DEBUG_MODE
)

class Employee(BaseModel):
    name: str
    department: str

employees = [
    {"id": 1, "name": "Alice", "department": "Engineering"},
    {"id": 2, "name": "Bob", "department": "DevOps"}
]


@app.get("/")
def home():
    return {
        "message": f"Welcome to {APP_NAME}!",
        "environment": APP_ENV,
        "debug": DEBUG_MODE
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/employees")
def get_employees():
    return employees


@app.get("/employees/{employee_id}")
def get_employee(employee_id: int):
    for employee in employees:
        if employee["id"] == employee_id:
            return employee

    raise HTTPException(status_code=404, detail="Employee not found")


@app.post("/employees", status_code=201)
def create_employee(employee: Employee):
    new_id = max((e["id"] for e in employees), default=0) + 1

    new_employee = {
        "id": new_id,
        **employee.model_dump()
    }

    employees.append(new_employee)
    return new_employee