from fastapi import APIRouter, Depends
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.models import UserCreate, LoginRequest, TokenResponse
from app.controllers.auth_controller import register_user, login_user
from app.config import get_database


router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register")
async def register(data: UserCreate, db: AsyncIOMotorDatabase = Depends(get_database)):
    return await register_user(data, db)


@router.post("/login", response_model=TokenResponse)
async def login(data: LoginRequest, db: AsyncIOMotorDatabase = Depends(get_database)):
    return await login_user(data, db)


