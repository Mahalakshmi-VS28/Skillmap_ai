import json
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

from app.database import get_db
from app.models.user import User
from app.models.profile import StudentProfile
from app.core.security import get_current_active_user
from app.services.knowledge_base import ALL_SKILLS, CAREER_SKILLS

router = APIRouter(prefix="/api/profile", tags=["Student Profile"])


class ProfileCreate(BaseModel):
    education: Optional[str] = None
    department: Optional[str] = None
    year_of_study: Optional[str] = None
    skills: Optional[List[str]] = []
    interests: Optional[List[str]] = []
    career_goal: Optional[str] = None
    skill_level: Optional[str] = "Beginner"
    bio: Optional[str] = None


class ProfileResponse(BaseModel):
    id: int
    user_id: int
    education: Optional[str]
    department: Optional[str]
    year_of_study: Optional[str]
    skills: List[str]
    interests: List[str]
    career_goal: Optional[str]
    skill_level: Optional[str]
    bio: Optional[str]
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True


def _parse_json_field(value, default=None):
    if default is None:
        default = []
    if not value:
        return default
    try:
        return json.loads(value)
    except (json.JSONDecodeError, TypeError):
        return default


@router.get("/me", response_model=ProfileResponse)
def get_my_profile(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    profile = db.query(StudentProfile).filter(StudentProfile.user_id == current_user.id).first()
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found. Please create your profile.")
    
    return {
        "id": profile.id,
        "user_id": profile.user_id,
        "education": profile.education,
        "department": profile.department,
        "year_of_study": profile.year_of_study,
        "skills": _parse_json_field(profile.skills),
        "interests": _parse_json_field(profile.interests),
        "career_goal": profile.career_goal,
        "skill_level": profile.skill_level,
        "bio": profile.bio,
        "updated_at": profile.updated_at,
    }


@router.post("/me", response_model=ProfileResponse)
def create_or_update_profile(
    data: ProfileCreate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    profile = db.query(StudentProfile).filter(StudentProfile.user_id == current_user.id).first()
    
    skills_json = json.dumps(data.skills or [])
    interests_json = json.dumps(data.interests or [])
    
    if profile:
        profile.education = data.education
        profile.department = data.department
        profile.year_of_study = data.year_of_study
        profile.skills = skills_json
        profile.interests = interests_json
        profile.career_goal = data.career_goal
        profile.skill_level = data.skill_level
        profile.bio = data.bio
        profile.updated_at = datetime.utcnow()
    else:
        profile = StudentProfile(
            user_id=current_user.id,
            education=data.education,
            department=data.department,
            year_of_study=data.year_of_study,
            skills=skills_json,
            interests=interests_json,
            career_goal=data.career_goal,
            skill_level=data.skill_level,
            bio=data.bio,
        )
        db.add(profile)
    
    db.commit()
    db.refresh(profile)
    
    return {
        "id": profile.id,
        "user_id": profile.user_id,
        "education": profile.education,
        "department": profile.department,
        "year_of_study": profile.year_of_study,
        "skills": _parse_json_field(profile.skills),
        "interests": _parse_json_field(profile.interests),
        "career_goal": profile.career_goal,
        "skill_level": profile.skill_level,
        "bio": profile.bio,
        "updated_at": profile.updated_at,
    }


@router.get("/skills-list")
def get_all_skills():
    return {"skills": ALL_SKILLS}


@router.get("/careers-list")
def get_all_careers():
    return {
        "careers": [
            {
                "name": name,
                "description": data["description"],
                "avg_salary": data["avg_salary"],
                "job_growth": data["job_growth"],
            }
            for name, data in CAREER_SKILLS.items()
        ]
    }
