import json
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import User
from app.models.profile import StudentProfile
from app.models.assessment import Assessment
from app.models.roadmap import RoadmapTask
from app.core.security import get_current_active_user
from app.services.recommendation_engine import (
    analyze_skill_gap,
    generate_career_recommendations,
    get_project_recommendations,
    get_overall_skill_score,
)

router = APIRouter(prefix="/api/dashboard", tags=["Dashboard"])


@router.get("/stats")
def get_dashboard_stats(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get complete dashboard statistics."""
    profile = db.query(StudentProfile).filter(StudentProfile.user_id == current_user.id).first()
    
    # Get assessment scores
    assessments = db.query(Assessment).filter(Assessment.user_id == current_user.id).all()
    scores = {}
    for a in assessments:
        if a.skill_name not in scores:
            scores[a.skill_name] = a.score
    
    # Get roadmap progress
    all_tasks = db.query(RoadmapTask).filter(RoadmapTask.user_id == current_user.id).all()
    completed_tasks = [t for t in all_tasks if t.is_completed]
    
    if profile:
        try:
            skills = json.loads(profile.skills) if profile.skills else []
            interests = json.loads(profile.interests) if profile.interests else []
        except (json.JSONDecodeError, TypeError):
            skills, interests = [], []
        
        career_goal = profile.career_goal or "Full Stack Developer"
        skill_level = profile.skill_level or "Beginner"
        
        gap_analysis = analyze_skill_gap(career_goal, skills, scores, skill_level)
        career_recs = generate_career_recommendations(skills, scores, skill_level, interests)
        projects = get_project_recommendations(career_goal, skill_level, skills)
        overall_score = get_overall_skill_score(scores, skills)
        
        return {
            "user": {
                "name": current_user.name,
                "email": current_user.email,
            },
            "profile": {
                "career_goal": career_goal,
                "education": profile.education,
                "department": profile.department,
                "year_of_study": profile.year_of_study,
                "skill_level": skill_level,
                "skills_count": len(skills),
                "skills": skills,
            },
            "metrics": {
                "overall_skill_score": overall_score,
                "career_readiness": gap_analysis["career_readiness_score"],
                "skill_gap_percentage": gap_analysis["skill_gap_percentage"],
                "assessments_taken": len(scores),
                "roadmap_total": len(all_tasks),
                "roadmap_completed": len(completed_tasks),
                "roadmap_progress": round(len(completed_tasks) / len(all_tasks) * 100, 1) if all_tasks else 0,
            },
            "skill_gap": {
                "existing_skills": gap_analysis["existing_skills"][:6],
                "missing_skills": gap_analysis["missing_skills"][:5],
                "skills_to_improve": gap_analysis["skills_to_improve"][:5],
                "career_description": gap_analysis["career_description"],
            },
            "assessment_scores": [
                {
                    "skill": k,
                    "score": v,
                    "level": "Advanced" if v >= 80 else ("Intermediate" if v >= 50 else "Beginner"),
                }
                for k, v in scores.items()
            ],
            "career_recommendations": career_recs[:3],
            "projects": projects[:3],
            "roadmap_tasks": [
                {
                    "id": t.id,
                    "title": t.task_title,
                    "skill": t.skill_name,
                    "week": t.week_number,
                    "type": t.task_type,
                    "is_completed": t.is_completed,
                    "hours": t.estimated_hours,
                }
                for t in sorted(all_tasks, key=lambda x: x.week_number)[:8]
            ],
        }
    
    # No profile yet — return minimal data
    return {
        "user": {"name": current_user.name, "email": current_user.email},
        "profile": None,
        "metrics": {
            "overall_skill_score": 0,
            "career_readiness": 0,
            "skill_gap_percentage": 100,
            "assessments_taken": 0,
            "roadmap_total": 0,
            "roadmap_completed": 0,
            "roadmap_progress": 0,
        },
        "skill_gap": None,
        "assessment_scores": [],
        "career_recommendations": [],
        "projects": [],
        "roadmap_tasks": [],
    }
