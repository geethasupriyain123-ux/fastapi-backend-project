from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from app.db import SessionLocal, engine, Base
from app.models import User, Task
from app.schemas import UserCreate, Login, TaskCreate
from app.auth import hash_password, verify_password, create_token, decode_token

Base.metadata.create_all(bind=engine)

app = FastAPI()

# ---------------- CORS ----------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------- SECURITY (Swagger + Frontend compatible) ----------------
security = HTTPBearer()

# ---------------- DB ----------------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ---------------- AUTH USER ----------------
def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):
    token = credentials.credentials  # <-- JWT token

    data = decode_token(token)

    if not data:
        raise HTTPException(status_code=401, detail="Invalid token")

    user = db.query(User).filter(User.id == data["id"]).first()

    if not user:
        raise HTTPException(status_code=401, detail="User not found")

    return user

# ---------------- REGISTER ----------------
@app.post("/register")
def register(user: UserCreate, db: Session = Depends(get_db)):
    new_user = User(
        email=user.email,
        password=hash_password(user.password),
        role="user"
    )
    db.add(new_user)
    db.commit()
    return {"message": "User created"}

# ---------------- LOGIN ----------------
@app.post("/login")
def login(user: Login, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.email == user.email).first()

    if not db_user or not verify_password(user.password, db_user.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_token({"id": db_user.id, "role": db_user.role})

    # IMPORTANT: return token clearly for frontend
    return {"access_token": token}

# ---------------- CREATE TASK ----------------
@app.post("/tasks")
def create_task(
    task: TaskCreate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    new_task = Task(title=task.title, owner_id=user.id)
    db.add(new_task)
    db.commit()
    return {"message": "Task created"}

# ---------------- GET TASKS ----------------
@app.get("/tasks")
def get_tasks(
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    if user.role == "admin":
        return db.query(Task).all()

    return db.query(Task).filter(Task.owner_id == user.id).all()

# ---------------- DELETE TASK ----------------
@app.delete("/tasks/{task_id}")
def delete_task(
    task_id: int,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    task = db.query(Task).filter(Task.id == task_id).first()

    if not task:
        raise HTTPException(status_code=404, detail="Not found")

    if user.role != "admin" and task.owner_id != user.id:
        raise HTTPException(status_code=403, detail="Not allowed")

    db.delete(task)
    db.commit()
    return {"message": "Deleted"}