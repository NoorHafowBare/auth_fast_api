from fastapi import APIRouter, HTTPException, status, Depends
from app.schemas.user import UserCreate, UserResponse, UserLogin
from app.utils.security import hash_password, verify_password, create_access_token
from app.db.database import get_db_connection
from datetime import datetime, timedelta
from fastapi.responses import JSONResponse

router = APIRouter(prefix="/auth", tags=["Authentication"])

# Helper: Check if user exists
def get_user_by_username(username: str, conn):
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE username=%s", (username,))
    user = cur.fetchone()
    cur.close()
    return user

def get_user_by_email(email: str, conn):
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE email=%s", (email,))
    user = cur.fetchone()
    cur.close()
    return user

# Signup endpoint
@router.post("/signup", response_model=UserResponse)
def signup(user: UserCreate):
    conn = get_db_connection()

    # Check if username/email exists
    if get_user_by_username(user.username, conn):
        conn.close()
        raise HTTPException(status_code=400, detail="Username already exists")
    if get_user_by_email(user.email, conn):
        conn.close()
        raise HTTPException(status_code=400, detail="Email already exists")

    # Hash password
    hashed_password = hash_password(user.password)

    # Insert user into DB
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO users (username, email, password_hash, role, profile_picture)
        VALUES (%s, %s, %s, %s, %s) RETURNING id, username, email, role, last_login, profile_picture, is_active, created_at, updated_at
    """, (user.username, user.email, hashed_password, "user", user.profile_picture))
    new_user = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()

    # Return response
    return UserResponse(
        id=new_user[0],
        username=new_user[1],
        email=new_user[2],
        role=new_user[3],
        last_login=new_user[4],
        profile_picture=new_user[5],
        is_active=new_user[6],
        created_at=new_user[7],
        updated_at=new_user[8]
    )

# Login endpoint
@router.post("/login")
def login(user: UserLogin):
    conn = get_db_connection()
    # Try to find user by username first, then by email
    db_user = get_user_by_username(user.identifier, conn)
    if not db_user:
        db_user = get_user_by_email(user.identifier, conn)
    
    if not db_user:
        conn.close()
        raise HTTPException(status_code=401, detail="Invalid username/email or password")

    user_id, username, email, password_hash, role, last_login, profile_picture, is_active, created_at, updated_at = db_user

    if not verify_password(user.password, password_hash):
        conn.close()
        raise HTTPException(status_code=401, detail="Invalid username or password")

    # Update last login
    cur = conn.cursor()
    cur.execute("UPDATE users SET last_login=%s WHERE id=%s", (datetime.utcnow(), user_id))
    conn.commit()
    cur.close()
    conn.close()

    # Create JWT token
    token_data = {"user_id": user_id, "username": username, "role": role}
    access_token = create_access_token(token_data)

    return JSONResponse(
        status_code=200,
        content={
            "access_token": access_token,
            "token_type": "bearer",
            "role": role,
            "message": f"Welcome {username}!"
        }
    )
