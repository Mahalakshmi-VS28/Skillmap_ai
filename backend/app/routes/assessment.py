import json
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
from datetime import datetime

from app.database import get_db
from app.models.user import User
from app.models.assessment import Assessment
from app.core.security import get_current_active_user
from app.services.recommendation_engine import (
    get_assessment_questions,
    calculate_assessment_score,
    get_skill_level_label,
)

router = APIRouter(prefix="/api/assessment", tags=["Skill Assessment"])


class AssessmentSubmit(BaseModel):
    skill_name: str
    answers: List[int]  # index of selected answer for each question


class AssessmentResult(BaseModel):
    id: int
    skill_name: str
    score: float
    level: str
    correct_count: int
    total_questions: int
    per_question_results: List[Dict[str, Any]]
    taken_at: datetime


@router.get("/questions/{skill_name}")
def get_questions(
    skill_name: str,
    current_user: User = Depends(get_current_active_user)
):
    """Get assessment questions for a specific skill (without answers)."""
    questions = get_assessment_questions(skill_name)
    return {
        "skill_name": skill_name,
        "questions": questions,
        "total_questions": len(questions),
    }


@router.post("/submit")
def submit_assessment(
    submission: AssessmentSubmit,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Submit assessment answers and get scored results."""
    result = calculate_assessment_score(submission.skill_name, submission.answers)
    
    # Save to database
    assessment = Assessment(
        user_id=current_user.id,
        skill_name=submission.skill_name,
        score=result["score"],
        level=result["level"],
        answers=json.dumps(submission.answers),
        results=json.dumps(result["per_question_results"]),
        taken_at=datetime.utcnow(),
    )
    db.add(assessment)
    db.commit()
    db.refresh(assessment)
    
    return {
        "id": assessment.id,
        "skill_name": submission.skill_name,
        "score": result["score"],
        "level": result["level"],
        "correct_count": result["correct_count"],
        "total_questions": result["total_questions"],
        "per_question_results": result["per_question_results"],
        "taken_at": assessment.taken_at,
        "message": f"Assessment completed! You scored {result['score']:.1f}% and are classified as {result['level']} in {submission.skill_name}."
    }


@router.get("/results")
def get_all_results(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get all assessment results for the current user."""
    assessments = (
        db.query(Assessment)
        .filter(Assessment.user_id == current_user.id)
        .order_by(Assessment.taken_at.desc())
        .all()
    )
    
    # Return latest result per skill
    seen_skills = {}
    all_results = []
    
    for a in assessments:
        result = {
            "id": a.id,
            "skill_name": a.skill_name,
            "score": a.score,
            "level": a.level,
            "taken_at": a.taken_at,
        }
        all_results.append(result)
        if a.skill_name not in seen_skills:
            seen_skills[a.skill_name] = {
                "score": a.score,
                "level": a.level,
                "taken_at": a.taken_at,
            }
    
    return {
        "all_results": all_results,
        "latest_by_skill": seen_skills,
        "scores_dict": {k: v["score"] for k, v in seen_skills.items()},
    }


@router.get("/results/{skill_name}")
def get_skill_result(
    skill_name: str,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get the latest assessment result for a specific skill."""
    assessment = (
        db.query(Assessment)
        .filter(Assessment.user_id == current_user.id, Assessment.skill_name == skill_name)
        .order_by(Assessment.taken_at.desc())
        .first()
    )
    
    if not assessment:
        raise HTTPException(status_code=404, detail=f"No assessment found for {skill_name}")
    
    return {
        "id": assessment.id,
        "skill_name": assessment.skill_name,
        "score": assessment.score,
        "level": assessment.level,
        "per_question_results": json.loads(assessment.results) if assessment.results else [],
        "taken_at": assessment.taken_at,
    }
