from sqlalchemy import Column, Integer, String, Text, Date, ForeignKey
from sqlalchemy.orm import relationship
from .base import Base

class Experience(Base):
    """Model for work experience entries."""
    __tablename__ = "experiences"
    
    company = Column(String(255), nullable=False, index=True)
    role = Column(String(255), nullable=False)
    location = Column(String(255), nullable=True)
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=True)  # Null means currently working here
    description = Column(Text, nullable=True)
    
    # Relationships
    bullets = relationship("Bullet", back_populates="experience", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<Experience(id={self.id}, company='{self.company}', role='{self.role}')>"


class Bullet(Base):
    """Model for bullet points under work experience."""
    __tablename__ = "bullets"
    
    experience_id = Column(Integer, ForeignKey("experiences.id", ondelete="CASCADE"), nullable=False)
    text = Column(Text, nullable=False)
    tags = Column(String(255), nullable=True)  # Comma-separated tags for categorization
    
    # Relationships
    experience = relationship("Experience", back_populates="bullets")
    
    def __repr__(self):
        return f"<Bullet(id={self.id}, experience_id={self.experience_id}'>"
