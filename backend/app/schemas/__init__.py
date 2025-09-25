# Import all schemas to ensure they're registered with Pydantic
from .base import BaseSchema
from .experience import ExperienceCreate, ExperienceUpdate, ExperienceInDB, ExperienceResponse
from .bullet import BulletCreate, BulletUpdate, BulletInDB, BulletResponse
from .project import ProjectCreate, ProjectUpdate, ProjectInDB, ProjectResponse
from .skill import SkillCreate, SkillUpdate, SkillInDB, SkillResponse

# Re-export all schemas
__all__ = [
    'BaseSchema',
    'ExperienceCreate', 'ExperienceUpdate', 'ExperienceInDB', 'ExperienceResponse',
    'BulletCreate', 'BulletUpdate', 'BulletInDB', 'BulletResponse',
    'ProjectCreate', 'ProjectUpdate', 'ProjectInDB', 'ProjectResponse',
    'SkillCreate', 'SkillUpdate', 'SkillInDB', 'SkillResponse',
]
