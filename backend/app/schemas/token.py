from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field

class Token(BaseModel):
    """Schema for an access token."""
    access_token: str
    token_type: str = "bearer"
    refresh_token: Optional[str] = None

class TokenPayload(BaseModel):
    """Schema for the payload of a JWT token."""
    sub: Optional[str] = None  # subject (user ID or username)
    exp: Optional[datetime] = None  # expiration time
    type: Optional[str] = None  # token type (access or refresh)
