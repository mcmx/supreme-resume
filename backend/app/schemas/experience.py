from datetime import date
from typing import List, Optional
from pydantic import Field
from .base import BaseSchema, BaseCreateSchema, BaseUpdateSchema, BaseInDBSchema

class BulletBase(BaseSchema):
    """Base schema for bullet points."""
    text: str = Field(..., max_length=1000, description="The content of the bullet point")
    tags: Optional[str] = Field(None, max_length=255, description="Comma-separated tags for categorization")

class BulletCreate(BulletBase, BaseCreateSchema):
    """Schema for creating a new bullet point."""
    pass

class BulletUpdate(BulletBase, BaseUpdateSchema):
    """Schema for updating a bullet point."""
    text: Optional[str] = Field(None, max_length=1000)
    tags: Optional[str] = Field(None, max_length=255)

class BulletInDB(BulletBase, BaseInDBSchema):
    """Schema for a bullet point in the database."""
    experience_id: int

class BulletResponse(BulletInDB):
    """Schema for returning bullet point data in API responses."""
    pass

class ExperienceBase(BaseSchema):
    """Base schema for experience entries."""
    company: str = Field(..., max_length=255, description="Name of the company")
    role: str = Field(..., max_length=255, description="Job title or role")
    location: Optional[str] = Field(None, max_length=255, description="Location of the company")
    start_date: date = Field(..., description="Start date of employment")
    end_date: Optional[date] = Field(None, description="End date of employment, null if current")
    description: Optional[str] = Field(None, description="Brief description of the role")

class ExperienceCreate(ExperienceBase, BaseCreateSchema):
    """Schema for creating a new experience entry."""
    bullets: List[BulletCreate] = []

class ExperienceUpdate(ExperienceBase, BaseUpdateSchema):
    """Schema for updating an experience entry."""
    company: Optional[str] = Field(None, max_length=255)
    role: Optional[str] = Field(None, max_length=255)
    location: Optional[str] = Field(None, max_length=255)
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    description: Optional[str] = None

class ExperienceInDB(ExperienceBase, BaseInDBSchema):
    """Schema for an experience entry in the database."""
    pass

class ExperienceResponse(ExperienceInDB):
    """Schema for returning experience data in API responses."""
    bullets: List[BulletResponse] = []

    class Config:
        from_attributes = True  # Enable ORM mode for relationship loading
