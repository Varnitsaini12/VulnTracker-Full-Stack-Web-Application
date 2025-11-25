from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, field_validator, EmailStr
from app.database import users_db
from passlib.context import CryptContext
from datetime import datetime, timedelta
from typing import Optional
import jwt
import re

router = APIRouter()

SECRET_KEY = "thisisaverysecretjwtkeyandcanonlybewrittenbyvsandsaini"
ALGORITHM = "HS256"

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

fake_users_db = []

class UserBase(BaseModel):
    email: Optional[EmailStr] = str
    username: str
    password: str
    
    @field_validator("password")
    def validate_password(cls, v):
        if len(v) < 8:
            raise ValueError("Password must be at least 8 characters long")

        if not re.search(r"[A-Z]", v):
            raise ValueError("Password must include at least one uppercase letter")

        if not re.search(r"[a-z]", v):
            raise ValueError("Password must include at least one lowercase letter")

        if not re.search(r"[0-9]", v):
            raise ValueError("Password must include at least one number")

        if not re.search(r"[\W_]", v):
            raise ValueError("Password must include at least one special character")

        return v 
class User(UserBase):
    id: int
    
def hash_password(password: str):
    return pwd_context.hash(password)

def verify_password(password, hashed_pass):
    return pwd_context.verify(password, hashed_pass)

    
@router.post("/register")
def register(user: UserBase):
    for u in users_db:
        if u["email"] == user.email:
            raise HTTPException(status_code=400, detail="User already exists")
    hashed = hash_password(user.password)
    users_db.append({"id": len(users_db)+1, "email":user.email, "username": user.username, "password": hashed})
    return {"message": f"{user.username} Registered successfully"}

@router.post("/login")
def login(user: UserBase):
    for u in users_db:
        if u["username"] == user.username:
            if verify_password(user.password, u["password"]):
                token = jwt.encode(
                    {
                        "user_id": u["id"],
                        "exp": datetime.utcnow() + timedelta(hours=2)
                    },
                    SECRET_KEY,
                    algorithm=ALGORITHM
                )
                return {"message": "Login Successful", "username": user.username, "access_token": token}
        raise HTTPException(status_code=401, detail="Invalid credentials")
    raise HTTPException(status_code=401, detail="Invalid credentials")
    
    