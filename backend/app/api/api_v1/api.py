from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_db
from app.api.api_v1.endpoints import (
    experiences, projects, skills, auth, resume
)

api_router = APIRouter()

# Include all API endpoints
api_router.include_router(
    experiences.router, 
    prefix="/experiences", 
    tags=["experiences"]
)
api_router.include_router(
    projects.router, 
    prefix="/projects", 
    tags=["projects"]
)
api_router.include_router(
    skills.router, 
    prefix="/skills", 
    tags=["skills"]
)
api_router.include_router(
    auth.router, 
    prefix="/auth", 
    tags=["authentication"]
)
api_router.include_router(
    resume.router, 
    prefix="/resume", 
    tags=["resume"]
)
