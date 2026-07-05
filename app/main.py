from fastapi import FastAPI
from app.schemas.user import UserCreate
from app.database.connection import get_connection

app = FastAPI(
    title="Project ASCEND API",
    description="AI Learning Companion Backend",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to Project ASCEND 🚀"
    }


@app.get("/about")
def about():
    return {
        "project": "Project ASCEND",
        "purpose": "AI Learning Companion",
        "developer": "San"
    }


@app.get("/health")
def health():
    return {
        "status": "Healthy",
        "server": "Running",
        "version": "1.0.0"
    }


@app.get("/profile")
def profile():
    return {
        "name": "San",
        "goal": "Become an AI & ML Engineer",
        "current_project": "Project ASCEND"
    }

@app.post("/register")
def register_user(user: UserCreate):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
    INSERT INTO users (username, email, mobile)
    VALUES (?, ?, ?)
    """, (
        user.username, 
        user.email, 
        user.mobile
        )
    )

    connection.commit()

    connection.close()

    return {
        "message": "User registered successfully."
    }

@app.get("/users")
def get_users():
    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("SELECT * FROM users")

    rows = cursor.fetchall()

    users = []
    for row in rows:
        user = {
            "id": row[0],
            "username": row[1],
            "email": row[2],
            "mobile": row[3],
            "created_at": row[4],
            "updated_at": row[5]
        }
        users.append(user)
        
    connection.close()

    return {
        "users": users
    }