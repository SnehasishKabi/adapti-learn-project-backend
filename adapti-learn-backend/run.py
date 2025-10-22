#!/usr/bin/env python3
"""
Run script for AdaptiLearn Backend
"""
import uvicorn
import os
from app.main import app

if __name__ == "__main__":
    # Set default environment variables if not set
    os.environ.setdefault("MONGODB_URI", "mongodb://localhost:27017")
    os.environ.setdefault("MONGODB_DB", "adapti_learn")
    os.environ.setdefault("JWT_SECRET", "your-super-secret-jwt-key-change-this-in-production")
    os.environ.setdefault("JWT_ALG", "HS256")
    os.environ.setdefault("CLIENT_ORIGINS", "http://localhost:5173,http://localhost:3000,http://127.0.0.1:5173,http://127.0.0.1:3000")
    # VAPI defaults (override via real environment in production)
    os.environ.setdefault("VAPI_API_KEY", "bed2d8fb-98f6-4343-ade3-0e16a129c9a4")
    os.environ.setdefault("VAPI_OPENAI_PROVIDER", "openai")
    os.environ.setdefault("VAPI_OPENAI_MODEL", "gpt-4")  # Fix model name
    os.environ.setdefault("VAPI_11LABS_VOICE_PROVIDER", "11labs") 
    os.environ.setdefault("VAPI_11LABS_VOICE_ID", "burt")
    
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
