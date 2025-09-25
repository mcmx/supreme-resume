from typing import List, Optional
from datetime import date
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from app.core.database import get_db
from app.models.experience import Experience, Bullet
from app.schemas.experience import (
    ExperienceCreate, ExperienceUpdate, ExperienceResponse, 
    BulletCreate, BulletUpdate, BulletResponse
)

router = APIRouter()

# Experience Endpoints

@router.get("/", response_model=List[ExperienceResponse])
async def read_experiences(
    skip: int = 0, 
    limit: int = 100,
    db: AsyncSession = Depends(get_db)
):
    """Retrieve a list of all work experiences."""
    result = await db.execute(
        select(Experience)
        .order_by(Experience.start_date.desc())
        .offset(skip)
        .limit(limit)
    )
    experiences = result.scalars().all()
    return experiences

@router.post("/", response_model=ExperienceResponse, status_code=status.HTTP_201_CREATED)
async def create_experience(
    experience: ExperienceCreate,
    db: AsyncSession = Depends(get_db),
):
    """Create a new work experience entry."""
    db_experience = Experience(**experience.model_dump(exclude={"bullets"}))
    
    if experience.bullets:
        db_experience.bullets = [
            Bullet(**bullet.model_dump()) 
            for bullet in experience.bullets
        ]
    
    db.add(db_experience)
    await db.commit()
    await db.refresh(db_experience)
    return db_experience

@router.get("/{experience_id}", response_model=ExperienceResponse)
async def read_experience(
    experience_id: int,
    db: AsyncSession = Depends(get_db)
):
    """Get a specific work experience by ID."""
    result = await db.execute(
        select(Experience)
        .where(Experience.id == experience_id)
    )
    experience = result.scalars().first()
    
    if experience is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Experience not found"
        )
    
    return experience

@router.put("/{experience_id}", response_model=ExperienceResponse)
async def update_experience(
    experience_id: int,
    experience_update: ExperienceUpdate,
    db: AsyncSession = Depends(get_db)
):
    """Update a work experience entry."""
    result = await db.execute(
        select(Experience)
        .where(Experience.id == experience_id)
    )
    db_experience = result.scalars().first()
    
    if db_experience is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Experience not found"
        )
    
    # Update fields that were provided
    update_data = experience_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_experience, field, value)
    
    db.add(db_experience)
    await db.commit()
    await db.refresh(db_experience)
    
    return db_experience

@router.delete("/{experience_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_experience(
    experience_id: int,
    db: AsyncSession = Depends(get_db)
):
    """Delete a work experience entry."""
    result = await db.execute(
        select(Experience)
        .where(Experience.id == experience_id)
    )
    experience = result.scalars().first()
    
    if experience is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Experience not found"
        )
    
    await db.delete(experience)
    await db.commit()
    
    return {"ok": True}

# Bullet Endpoints

@router.post("/{experience_id}/bullets", response_model=BulletResponse, status_code=status.HTTP_201_CREATED)
async def create_bullet(
    experience_id: int,
    bullet: BulletCreate,
    db: AsyncSession = Depends(get_db)
):
    """Add a bullet point to a work experience."""
    # Check if experience exists
    result = await db.execute(
        select(Experience)
        .where(Experience.id == experience_id)
    )
    if not result.scalars().first():
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Experience not found"
        )
    
    db_bullet = Bullet(experience_id=experience_id, **bullet.model_dump())
    db.add(db_bullet)
    await db.commit()
    await db.refresh(db_bullet)
    
    return db_bullet

@router.put("/bullets/{bullet_id}", response_model=BulletResponse)
async def update_bullet(
    bullet_id: int,
    bullet_update: BulletUpdate,
    db: AsyncSession = Depends(get_db)
):
    """Update a bullet point."""
    result = await db.execute(
        select(Bullet)
        .where(Bullet.id == bullet_id)
    )
    db_bullet = result.scalars().first()
    
    if db_bullet is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Bullet not found"
        )
    
    # Update fields that were provided
    update_data = bullet_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_bullet, field, value)
    
    db.add(db_bullet)
    await db.commit()
    await db.refresh(db_bullet)
    
    return db_bullet

@router.delete("/bullets/{bullet_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_bullet(
    bullet_id: int,
    db: AsyncSession = Depends(get_db)
):
    """Delete a bullet point."""
    result = await db.execute(
        select(Bullet)
        .where(Bullet.id == bullet_id)
    )
    bullet = result.scalars().first()
    
    if bullet is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Bullet not found"
        )
    
    await db.delete(bullet)
    await db.commit()
    
    return {"ok": True}
