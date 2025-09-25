from sqlalchemy import Column, String, Integer, Text
from .base import Base

class Skill(Base):
    """Model for skills."""
    __tablename__ = "skills"
    
    name = Column(String(100), nullable=False, index=True)
    category = Column(String(100), nullable=False, index=True)  # e.g., "Programming", "Tools", "Languages"
    proficiency = Column(Integer, nullable=True)  # 1-5 scale
    years_of_experience = Column(Integer, nullable=True)
    description = Column(Text, nullable=True)
    
    def __repr__(self):
        return f"<Skill(id={self.id}, name='{self.name}', category='{self.category}')>"
