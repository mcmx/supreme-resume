from typing import Optional
from pydantic import Field, conint
from .base import BaseSchema, BaseCreateSchema, BaseUpdateSchema, BaseInDBSchema

class SkillBase(BaseSchema):
    """Base schema for skills."""
    name: str = Field(..., max_length=100, description="Name of the skill")
    category: str = Field(
        ..., 
        max_length=100, 
        description="Category of the skill (e.g., 'Programming', 'Tools', 'Languages')"
    )
    proficiency: Optional[conint(ge=1, le=5)] = Field(
        None, 
        description="Proficiency level from 1 (beginner) to 5 (expert)"
    )
    years_of_experience: Optional[conint(ge=0)] = Field(
        None, 
        description="Years of experience with this skill"
    )
    description: Optional[str] = Field(
        None, 
        description="Additional details or context about the skill"
    )

class SkillCreate(SkillBase, BaseCreateSchema):
    """Schema for creating a new skill entry."""
    pass

class SkillUpdate(SkillBase, BaseUpdateSchema):
    """Schema for updating a skill entry."""
    name: Optional[str] = Field(None, max_length=100)
    category: Optional[str] = Field(None, max_length=100)
    proficiency: Optional[conint(ge=1, le=5)] = None
    years_of_experience: Optional[conint(ge=0)] = None
    description: Optional[str] = None

class SkillInDB(SkillBase, BaseInDBSchema):
    """Schema for a skill entry in the database."""
    pass

class SkillResponse(SkillInDB):
    """Schema for returning skill data in API responses."""
    pass
