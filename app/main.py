from fastapi import FastAPI
from fastapi import HTTPException
from fastapi import Depends
from fastapi import Header
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from sqlalchemy.orm import Session

from .database import Base
from .database import engine
from .database import get_db

from .models import User
from .models import UserMedicalCondition

from .schemas import LoginRequest
from .schemas import UpdateProfileRequest

from .auth import create_token
from .auth import decode_token
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

Base.metadata.create_all(bind=engine)


def get_current_user(
    authorization: str = Header(...),
    db: Session = Depends(get_db)
):

    token = authorization.replace(
        "Bearer ",
        ""
    )

    payload = decode_token(token)

    if not payload:
        raise HTTPException(
            status_code=401,
            detail="Invalid token"
        )

    user = db.query(User).filter(
        User.id == payload["user_id"]
    ).first()

    return user


@app.post("/login")
def login(
    request: LoginRequest,
    db: Session = Depends(get_db)
):

    user = db.query(User).filter(
        User.username == request.username
    ).first()

    if not user:
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )

    if user.password_hash != request.password:
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )

    return {
        "token": create_token(user)
    }


@app.get("/profile/me")
def my_profile(
    current_user=Depends(get_current_user)
):
    return {
        "id": current_user.id,
        "username": current_user.username,
        "full_name": current_user.full_name,
        "email": current_user.email,
        "is_admin": current_user.is_admin
    }

@app.put("/users/{user_id}")
def update_user(
    user_id: int,
    request: UpdateProfileRequest,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    if current_user.id != user_id:
        raise HTTPException(
            status_code=403,
            detail="You may only edit your own account"
        )

    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    if request.full_name is not None:
        user.full_name = request.full_name

    if request.email is not None:
        user.email = request.email

    # Vulnerable code: enables anyone to change admin privileges
    if request.is_admin is not None:
        user.is_admin = request.is_admin

    db.commit()

    return {
        "message": "Profile updated"
    }


@app.get("/profile/{user_id}")
def get_profile(
    user_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    if (
        not current_user.is_admin
        and current_user.id != user_id
    ):
        raise HTTPException(
            status_code=403,
            detail="Access denied"
        )

    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    conditions = db.query(
        UserMedicalCondition
    ).filter(
        UserMedicalCondition.user_id == user_id
    ).all()

    condition_list = []

    for c in conditions:
        condition_list.append({
            "condition": c.condition.name,
            "description": c.condition.description,
            "notes": c.notes
        })

    return {
        "id": user.id,
        "username": user.username,
        "full_name": user.full_name,
        "email": user.email,
        "medical_conditions": condition_list
    }

@app.get("/admin/users")
def all_users(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    if not current_user.is_admin:
        raise HTTPException(
            status_code=403,
            detail="Admins only"
        )

    users = db.query(User).all()

    return users

#separate endpoint to allow admins to promote users.
'''
@app.post("/admin/promote/{user_id}")
def promote_user(
    user_id: int,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    if not current_user.is_admin:
        raise HTTPException(
            status_code=403,
            detail="Admins only"
        )

    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    user.is_admin = True

    db.commit()

    return {
        "message": f"{user.username} promoted to admin"
    }
    '''

app.mount(
    "/",
    StaticFiles(
        directory="frontend",
        html=True
    ),
    name="frontend"
)