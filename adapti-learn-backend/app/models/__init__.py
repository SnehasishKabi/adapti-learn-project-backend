from typing import Optional
from pydantic import BaseModel, Field


class UserCreate(BaseModel):
    username: str = Field(min_length=3, max_length=50)
    password: str = Field(min_length=6, max_length=128)


class UserDB(BaseModel):
    id: str
    username: str
    password_hash: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class LoginRequest(BaseModel):
    username: str
    password: str


class LearningStyleSet(BaseModel):
    style: str


class ContentItem(BaseModel):
    style: str
    contentType: str
    contentValue: str


