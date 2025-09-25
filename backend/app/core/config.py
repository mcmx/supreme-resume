from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    PROJECT_NAME: str = "Resume Tailor"
    VERSION: str = "0.1.0"
    API_V1_STR: str = "/api/v1"
    
    # Database settings
    DB_URL: str = "sqlite+libsql://localhost/resume_tailor.db"
    TURSO_DB_URL: Optional[str] = None
    TURSO_AUTH_TOKEN: Optional[str] = None
    
    # Get database URL from environment variables or use SQLite by default
    @property
    def DATABASE_URL(self) -> str:
        if self.TURSO_DB_URL and self.TURSO_AUTH_TOKEN:
            return f"{self.TURSO_DB_URL}?authToken={self.TURSO_AUTH_TOKEN}"
        return self.DB_URL
    
    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()
