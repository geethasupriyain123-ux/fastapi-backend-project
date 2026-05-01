# 📌 Scalable REST API with Authentication & Role-Based Access

## 🧠 About
This project is a backend system built using FastAPI. It demonstrates authentication, role-based access, and CRUD operations with a simple frontend to test APIs.

---

## 🚀 Features

- User registration and login
- JWT authentication
- Password hashing (bcrypt)
- Role-based access (user & admin)
- Task CRUD operations
- Simple frontend (HTML + JS)

---

## 🛠 Tech Stack

- FastAPI
- SQLAlchemy
- SQLite / MySQL
- JWT (Python-Jose)
- Passlib (bcrypt)
- HTML, CSS, JavaScript

---

## 📂 Project Structure

app/
│── main.py
│── models.py
│── db.py
│── auth.py
│── schemas.py

frontend/
│── login.html
│── dashboard.html

---

## ▶️ How to Run

Install dependencies:
pip install -r requirements.txt

Start backend:
uvicorn app.main:app --reload

Open frontend:
open login.html in browser

---

## 🔗 API Endpoints

Authentication:
- POST /register
- POST /login

Tasks:
- POST /tasks
- GET /tasks
- DELETE /tasks/{id}

---

## 📸 API Docs
Swagger UI:
http://127.0.0.1:8000/docs

---

## ⚙️ Scalability
- JWT makes system stateless and scalable
- Database can be upgraded to PostgreSQL/MySQL
- Redis can be added for caching
- Docker can be used for deployment

---

## 🧪 Flow

1. Register user  
2. Login and get token  
3. Store token in frontend  
4. Add task  
5. View tasks  
6. Delete task  

---

## 📌 Summary
A secure and modular backend system with authentication, role-based access, and frontend integration.