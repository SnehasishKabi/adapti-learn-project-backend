from datetime import datetime, timedelta, timezone
from typing import Optional

from fastapi import HTTPException, status, Depends
from passlib.context import CryptContext
import jwt
from motor.motor_asyncio import AsyncIOMotorDatabase
from bson import ObjectId
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.config import get_settings
from app.config import get_database
from app.models import UserCreate, LoginRequest, TokenResponse


password_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(plain_password: str) -> str:
    return password_context.hash(plain_password)


def verify_password(plain_password: str, password_hash: str) -> bool:
    return password_context.verify(plain_password, password_hash)


def create_access_token(subject: str, expires_minutes: int = 60) -> str:
    settings = get_settings()
    now = datetime.now(tz=timezone.utc)
    expire = now + timedelta(minutes=expires_minutes)
    payload = {"sub": subject, "iat": int(now.timestamp()), "exp": int(expire.timestamp())}
    return jwt.encode(payload, settings.JWT_SECRET, algorithm=settings.JWT_ALG)


async def register_user(data: UserCreate, db: AsyncIOMotorDatabase = Depends(get_database)) -> dict:
    existing = await db["users"].find_one({"username": data.username})
    if existing:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Username already exists")
    password_hash = hash_password(data.password)
    res = await db["users"].insert_one({
        "username": data.username,
        "password_hash": password_hash,
    })
    return {"id": str(res.inserted_id), "username": data.username}


async def login_user(data: LoginRequest, db: AsyncIOMotorDatabase = Depends(get_database)) -> TokenResponse:
    user = await db["users"].find_one({"username": data.username})
    if not user or not verify_password(data.password, user.get("password_hash", "")):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    token = create_access_token(subject=str(user["_id"]))
    return TokenResponse(access_token=token)


async def get_user_from_token(token: str, db: AsyncIOMotorDatabase) -> dict:
    settings = get_settings()
    try:
        payload = jwt.decode(token, settings.JWT_SECRET, algorithms=[settings.JWT_ALG])
        user_id = payload.get("sub")
        if not user_id:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
        try:
            oid = ObjectId(user_id)
        except Exception:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token subject")
        user = await db["users"].find_one({"_id": oid})
        if not user:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found")
        return user
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token expired")
    except jwt.PyJWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token invalid")


auth_scheme = HTTPBearer(auto_error=True)


async def get_current_user(
    creds: HTTPAuthorizationCredentials = Depends(auth_scheme),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    return await get_user_from_token(creds.credentials, db)


