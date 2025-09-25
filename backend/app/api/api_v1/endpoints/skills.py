from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from app.core.database import get_db
from app.models.skill import Skill
from app.schemas.skill import SkillCreate, SkillUpdate, SkillResponse

router = APIRouter()

@router.get("/", response_model=List[SkillResponse])
async def read_skills(
    skip: int = 0, 
    limit: int = 100,
    category: Optional[str] = None,
    db: AsyncSession = Depends(get_db)
):
    """Retrieve a list of all skills, optionally filtered by category."""
    query = select(Skill).order_by(Skill.name)
    
    if category:
        query = query.where(Skill.category == category)
    
    query = query.offset(skip).limit(limit)
    
    result = await db.execute(query)
    skills = result.scalars().all()
    return skills

@router.get("/categories", response_model=List[str])
async def read_skill_categories(
    db: AsyncSession = Depends(get_db)
):
    """Retrieve a list of all skill categories."""
    result = await db.execute(
        select(Skill.category)
        .distinct()
        .order_by(Skill.category)
    )
    categories = [row[0] for row in result.all()]
    return categories

@router.post("/", response_model=SkillResponse, status_code=status.HTTP_201_CREATED)
async def create_skill(
    skill: SkillCreate,
    db: AsyncSession = Depends(get_db),
):
    """Create a new skill entry."""
    # Check if skill with same name and category already exists
    result = await db.execute(
        select(Skill)
        .where(
            (Skill.name == skill.name) & 
            (Skill.category == skill.category)
        )
    )
    if result.scalars().first():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="A skill with this name and category already exists"
        )
    
    db_skill = Skill(**skill.model_dump())
    
    db.add(db_skill)
    await db.commit()
    await db.refresh(db_skill)
    
    return db_skill

@router.get("/{skill_id}", response_model=SkillResponse)
async def read_skill(
    skill_id: int,
    db: AsyncSession = Depends(get_db)
):
    """Get a specific skill by ID."""
    result = await db.execute(
        select(Skill)
        .where(Skill.id == skill_id)
    )
    skill = result.scalars().first()
    
    if skill is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Skill not found"
        )
    
    return skill

@router.put("/{skill_id}", response_model=SkillResponse)
async def update_skill(
    skill_id: int,
    skill_update: SkillUpdate,
    db: AsyncSession = Depends(get_db)
):
    """Update a skill entry."""
    result = await db.execute(
        select(Skill)
        .where(Skill.id == skill_id)
    )
    db_skill = result.scalars().first()
    
    if db_skill is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Skill not found"
        )
    
    # Check if updating would create a duplicate
    if (skill_update.name is not None and skill_update.name != db_skill.name) or \
       (skill_update.category is not None and skill_update.category != db_skill.category):
        name = skill_update.name if skill_update.name is not None else db_skill.name
        category = skill_update.category if skill_update.category is not None else db_skill.category
        
        duplicate_result = await db.execute(
            select(Skill)
            .where(
                (Skill.name == name) & 
                (Skill.category == category) &
                (Skill.id != skill_id)
            )
        )
        if duplicate_result.scalars().first():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="A skill with this name and category already exists"
            )
    
    # Update fields that were provided
    update_data = skill_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_skill, field, value)
    
    db.add(db_skill)
    await db.commit()
    await db.refresh(db_skill)
    
    return db_skill

@router.delete("/{skill_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_skill(
    skill_id: int,
    db: AsyncSession = Depends(get_db)
):
    """Delete a skill entry."""
    result = await db.execute(
        select(Skill)
        .where(Skill.id == skill_id)
    )
    skill = result.scalars().first()
    
    if skill is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Skill not found"
        )
    
    await db.delete(skill)
    await db.commit()
    
    return {"ok": True}
