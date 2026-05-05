from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

# Enable CORS (VERY IMPORTANT)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow React app
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request body model
class LoginRequest(BaseModel):
    username: str
    password: str

# Dummy users
users = {
    "admin": {"password": "admin123", "role": "Admin", "status": "Active", "pendingTasks": 2},
    "student": {"password": "student123", "role": "Student", "status": "Active", "pendingTasks": 5},
    "teacher": {"password": "teacher123", "role": "Teacher", "status": "Busy", "pendingTasks": 3},
}

@app.post("/login")
def login(data: LoginRequest):
    user = users.get(data.username)

    if user and user["password"] == data.password:
        return {
            "status": user["status"],
            "role": user["role"],
            "pendingTasks": user["pendingTasks"]
        }

if data.username == "admin" and data.password == "admin123":
        return {
            "status": "Active",
            "role": "Admin",
            "pendingTasks": 2
        }
if data.username == "student" and data.password == "student123":
        return {
            "status": "Active",
            "role": "Student",
            "pendingTasks": 5
        }
if data.username == "teacher" and data.password == "teacher123":
        return {
            "status": "Busy",
            "role": "Teacher",
            "pendingTasks": 3
        }

    return {"message": "Invalid credentials"}from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/Products")
def get_products():
    return [
        {"name": "Laptop", "Price": 100000},
        {"name": "Phone", "Price": 10000},
        {"name": "Earphone", "Price": 3000}
    ]

class LoginRequest(BaseModel):
    username: str
    password: str

@app.post("/login")
def login(data: LoginRequest):
    if data.username == "admin" and data.password == "admin123":
        return {
            "UserStatus": 1,
            "UserRole": "Admin",
            "UserPendingTask": 1
        }
    if data.username == "student" and data.password == "student123":
        return {
            "UserStatus": 1,
            "UserRole": "student",
            "UserPendingTask": 5
        }
    if data.username == "staff" and data.password == "staff123":
        return {
            "UserStatus": 1,
            "UserRole": 3,
            "UserPendingTask": 8
        }

    raise HTTPException(status_code=401, detail="Invalid credentials")
    