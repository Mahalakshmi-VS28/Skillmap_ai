import json
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Dict, Any, Optional

from app.database import get_db
from app.models.user import User
from app.models.profile import StudentProfile
from app.models.assessment import Assessment
from app.core.security import get_current_active_user
from app.services.recommendation_engine import (
    analyze_skill_gap,
    generate_career_recommendations,
    get_project_recommendations,
)

router = APIRouter(prefix="/api/analysis", tags=["Skill Gap Analysis"])


def _get_student_data(user: User, db: Session):
    """Helper to get profile and assessment scores."""
    profile = db.query(StudentProfile).filter(StudentProfile.user_id == user.id).first()
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found. Please complete your profile first.")
    
    # Get latest assessment scores
    assessments = db.query(Assessment).filter(Assessment.user_id == user.id).all()
    scores = {}
    for a in assessments:
        if a.skill_name not in scores or a.taken_at > scores.get(f"{a.skill_name}_time", a.taken_at):
            scores[a.skill_name] = a.score
            scores[f"{a.skill_name}_time"] = a.taken_at
    # Clean up time keys
    scores = {k: v for k, v in scores.items() if not k.endswith("_time")}
    
    try:
        skills = json.loads(profile.skills) if profile.skills else []
        interests = json.loads(profile.interests) if profile.interests else []
    except (json.JSONDecodeError, TypeError):
        skills, interests = [], []
    
    return profile, skills, interests, scores


@router.get("/skill-gap")
def get_skill_gap_analysis(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get comprehensive skill gap analysis for the current user's career goal."""
    profile, skills, interests, scores = _get_student_data(current_user, db)
    
    career_goal = profile.career_goal or "Full Stack Developer"
    skill_level = profile.skill_level or "Beginner"
    
    analysis = analyze_skill_gap(career_goal, skills, scores, skill_level)
    return analysis


@router.get("/career-recommendations")
def get_career_recommendations(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get personalized career recommendations ranked by fit."""
    profile, skills, interests, scores = _get_student_data(current_user, db)
    skill_level = profile.skill_level or "Beginner"
    
    recommendations = generate_career_recommendations(skills, scores, skill_level, interests)
    return {"recommendations": recommendations}


@router.get("/projects")
def get_project_recs(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get project recommendations based on student's level and career goal."""
    profile, skills, interests, scores = _get_student_data(current_user, db)
    
    career_goal = profile.career_goal or "Full Stack Developer"
    skill_level = profile.skill_level or "Beginner"
    
    projects = get_project_recommendations(career_goal, skill_level, skills)
    return {"projects": projects}


@router.get("/summary")
def get_analysis_summary(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get a combined summary for the dashboard."""
    profile, skills, interests, scores = _get_student_data(current_user, db)
    
    career_goal = profile.career_goal or "Full Stack Developer"
    skill_level = profile.skill_level or "Beginner"
    
    gap_analysis = analyze_skill_gap(career_goal, skills, scores, skill_level)
    overall_score = sum(scores.values()) / len(scores) if scores else 0.0
    
    return {
        "career_goal": career_goal,
        "career_readiness": gap_analysis["career_readiness_score"],
        "skill_gap_percentage": gap_analysis["skill_gap_percentage"],
        "overall_skill_score": round(overall_score, 1),
        "skills_count": len(skills),
        "assessments_taken": len(scores),
        "top_missing_skills": [s["skill_name"] for s in gap_analysis["missing_skills"][:3]],
        "skills_to_improve": [s["skill_name"] for s in gap_analysis["skills_to_improve"][:3]],
    }
