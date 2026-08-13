from fastapi import APIRouter
from app.models.user import User
from app.services.user_service import (
    get_all_users,
    get_user,
    create_user
)

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@router.get("/")
def read_users():
    return get_all_users()

@router.get("/{user_id}")
def read_user(user_id: int):
    return get_user(user_id)

@router.post("/")
def add_user(user: User):
    return create_user(user)