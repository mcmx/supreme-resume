from pydantic import BaseModel, Field
from typing import Optional, Any
from datetime import datetime

class BaseSchema(BaseModel):
    """Base schema with common fields and configuration."""
    class Config:
        from_attributes = True  # Allows ORM mode in Pydantic v2
        json_encoders = {
            datetime: lambda v: v.isoformat() if v else None
        }

class BaseCreateSchema(BaseSchema):
    """Base schema for creating new records."""
    pass

class BaseUpdateSchema(BaseSchema):
    """Base schema for updating records with all fields optional."""
    pass

class BaseInDBSchema(BaseSchema):
    """Base schema for records in the database."""
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
