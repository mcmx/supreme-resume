from sqlalchemy import Column, String, Text, Date
from .base import Base

class Project(Base):
    """Model for project entries."""
    __tablename__ = "projects"
    
    name = Column(String(255), nullable=False, index=True)
    description = Column(Text, nullable=False)
    technologies = Column(String(255), nullable=True)  # Comma-separated list
    tags = Column(String(255), nullable=True)  # Comma-separated tags
    link = Column(String(512), nullable=True)  # URL to project
    role = Column(String(255), nullable=True)  # Role in the project
    start_date = Column(Date, nullable=True)
    end_date = Column(Date, nullable=True)
    
    def __repr__(self):
        return f"<Project(id={self.id}, name='{self.name}')>"
