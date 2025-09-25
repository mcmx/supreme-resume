from typing import Optional, Dict, Any
from fastapi import APIRouter, Depends, HTTPException, status, Query
from fastapi.responses import JSONResponse, Response
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
import json

from app.core.database import get_db
from app.models import Experience, Project, Skill
from app.schemas.experience import ExperienceResponse
from app.schemas.project import ProjectResponse
from app.schemas.skill import SkillResponse
from app.core.config import settings

router = APIRouter()

@router.get("/generate")
async def generate_resume(
    job_description: Optional[str] = Query(None, description="Job description to tailor the resume to"),
    include_experience: bool = True,
    include_projects: bool = True,
    include_skills: bool = True,
    db: AsyncSession = Depends(get_db)
):
    """
    Generate a resume based on the provided job description.
    
    If a job description is provided, the resume will be tailored to match it.
    Otherwise, a general resume will be generated with all available data.
    """
    result = {
        "summary": "",
        "experiences": [],
        "projects": [],
        "skills": [],
        "education": []
    }
    
    # Get experiences
    if include_experience:
        exp_result = await db.execute(
            select(Experience)
            .order_by(Experience.start_date.desc())
        )
        experiences = exp_result.scalars().all()
        result["experiences"] = [
            {
                "id": exp.id,
                "company": exp.company,
                "role": exp.role,
                "start_date": exp.start_date.isoformat() if exp.start_date else None,
                "end_date": exp.end_date.isoformat() if exp.end_date else None,
                "location": exp.location,
                "description": exp.description,
                "bullets": [
                    {
                        "id": bullet.id,
                        "text": bullet.text,
                        "tags": bullet.tags.split(",") if bullet.tags else []
                    }
                    for bullet in exp.bullets
                ]
            }
            for exp in experiences
        ]
    
    # Get projects
    if include_projects:
        proj_result = await db.execute(
            select(Project)
            .order_by(Project.name)
        )
        projects = proj_result.scalars().all()
        result["projects"] = [
            {
                "id": proj.id,
                "name": proj.name,
                "description": proj.description,
                "technologies": proj.technologies.split(",") if proj.technologies else [],
                "tags": proj.tags.split(",") if proj.tags else [],
                "link": proj.link,
                "role": proj.role,
                "start_date": proj.start_date.isoformat() if proj.start_date else None,
                "end_date": proj.end_date.isoformat() if proj.end_date else None
            }
            for proj in projects
        ]
    
    # Get skills
    if include_skills:
        skills_result = await db.execute(
            select(Skill)
            .order_by(Skill.category, Skill.name)
        )
        skills = skills_result.scalars().all()
        
        # Group skills by category
        skills_by_category: Dict[str, list] = {}
        for skill in skills:
            if skill.category not in skills_by_category:
                skills_by_category[skill.category] = []
            skills_by_category[skill.category].append({
                "id": skill.id,
                "name": skill.name,
                "proficiency": skill.proficiency,
                "years_of_experience": skill.years_of_experience,
                "description": skill.description
            })
        
        result["skills"] = [
            {
                "category": category,
                "items": items
            }
            for category, items in skills_by_category.items()
        ]
    
    # If job description is provided, use AI to tailor the resume
    if job_description:
        # TODO: Integrate with MCP/GPT to tailor the resume
        # For now, we'll just return the raw data
        result["summary"] = "Tailored resume based on job description (AI tailoring not yet implemented)"
    else:
        result["summary"] = "Professional resume with all available information"
    
    return result

@router.get("/export")
async def export_resume(
    format: str = Query("markdown", regex="^(markdown|pdf|docx)$"),
    job_description: Optional[str] = None,
    db: AsyncSession = Depends(get_db)
):
    """
    Export the resume in the specified format.
    
    Supported formats: markdown, pdf, docx
    """
    # First generate the resume data
    resume_data = await generate_resume(job_description=job_description, db=db)
    
    if format == "markdown":
        # Generate Markdown
        markdown = []
        
        # Add header
        markdown.append("# Professional Resume\n")
        
        # Add summary
        if resume_data["summary"]:
            markdown.append(f"## Summary\n{resume_data['summary']}\n")
        
        # Add skills
        if resume_data["skills"]:
            markdown.append("## Skills\n")
            for category in resume_data["skills"]:
                markdown.append(f"### {category['category']}")
                for item in category["items"]:
                    proficiency = f" ({item['proficiency']}/5)" if item.get('proficiency') else ""
                    years = f" - {item['years_of_experience']} years" if item.get('years_of_experience') else ""
                    markdown.append(f"- {item['name']}{proficiency}{years}")
                markdown.append("")
        
        # Add experience
        if resume_data["experiences"]:
            markdown.append("## Professional Experience\n")
            for exp in resume_data["experiences"]:
                markdown.append(f"### {exp['role']}")
                markdown.append(f"**{exp['company']}**")
                dates = []
                if exp['start_date']:
                    dates.append(exp['start_date'][:7])  # Just YYYY-MM
                if exp['end_date']:
                    dates.append(exp['end_date'][:7])
                else:
                    dates.append("Present")
                markdown.append(" • ".join(dates) + "\n")
                
                if exp['description']:
                    markdown.append(f"{exp['description']}\n")
                
                for bullet in exp['bullets']:
                    markdown.append(f"- {bullet['text']}")
                
                markdown.append("")
        
        # Add projects
        if resume_data["projects"]:
            markdown.append("## Projects\n")
            for proj in resume_data["projects"]:
                markdown.append(f"### {proj['name']}")
                if proj['role']:
                    markdown.append(f"*{proj['role']}*")
                
                if proj['technologies']:
                    markdown.append(f"**Technologies:** {', '.join(proj['technologies'])}\n")
                
                markdown.append(f"{proj['description']}\n")
                
                if proj['link']:
                    markdown.append(f"[View Project]({proj['link']})\n")
        
        # Return the markdown as plain text
        return Response(
            content="\n".join(markdown),
            media_type="text/markdown",
            headers={"Content-Disposition": "attachment; filename=resume.md"}
        )
    
    elif format in ["pdf", "docx"]:
        # For PDF and DOCX, we'll need to implement the conversion
        # This is a placeholder for future implementation
        return JSONResponse(
            status_code=status.HTTP_501_NOT_IMPLEMENTED,
            content={"detail": f"{format.upper()} export not yet implemented"}
        )
    
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={"detail": f"Unsupported format: {format}"}
    )
