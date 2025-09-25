from datetime import date
from typing import Optional
from pydantic import Field, HttpUrl
from .base import BaseSchema, BaseCreateSchema, BaseUpdateSchema, BaseInDBSchema

class ProjectBase(BaseSchema):
    """Base schema for project entries."""
    name: str = Field(..., max_length=255, description="Name of the project")
    description: str = Field(..., description="Detailed description of the project")
    technologies: Optional[str] = Field(
        None, 
        max_length=255, 
        description="Comma-separated list of technologies used"
    )
    tags: Optional[str] = Field(
        None, 
        max_length=255, 
        description="Comma-separated tags for categorization"
    )
    link: Optional[HttpUrl] = Field(
        None, 
        description="URL to the project (GitHub, live demo, etc.)"
    )
    role: Optional[str] = Field(
        None, 
        max_length=255, 
        description="Your role in the project"
    )
    start_date: Optional[date] = Field(
        None, 
        description="When work on the project started"
    )
    end_date: Optional[date] = Field(
        None, 
        description="When work on the project ended, if applicable"
    )

class ProjectCreate(ProjectBase, BaseCreateSchema):
    """Schema for creating a new project entry."""
    pass

class ProjectUpdate(ProjectBase, BaseUpdateSchema):
    """Schema for updating a project entry."""
    name: Optional[str] = Field(None, max_length=255)
    description: Optional[str] = None
    technologies: Optional[str] = Field(None, max_length=255)
    tags: Optional[str] = Field(None, max_length=255)
    link: Optional[HttpUrl] = None
    role: Optional[str] = Field(None, max_length=255)
    start_date: Optional[date] = None
    end_date: Optional[date] = None

class ProjectInDB(ProjectBase, BaseInDBSchema):
    """Schema for a project entry in the database."""
    pass

class ProjectResponse(ProjectInDB):
    """Schema for returning project data in API responses."""
    pass
