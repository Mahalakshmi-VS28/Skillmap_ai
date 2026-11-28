import json
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
from datetime import datetime

from app.database import get_db
from app.models.user import User
from app.models.profile import StudentProfile
from app.models.assessment import Assessment
from app.models.roadmap import RoadmapTask
from app.core.security import get_current_active_user
from app.services.recommendation_engine import generate_learning_roadmap

router = APIRouter(prefix="/api/roadmap", tags=["Learning Roadmap"])


class TaskComplete(BaseModel):
    is_completed: bool


@router.get("/generate")
def generate_roadmap(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Generate and save a personalized learning roadmap."""
    profile = db.query(StudentProfile).filter(StudentProfile.user_id == current_user.id).first()
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found. Please complete your profile first.")
    
    career_goal = profile.career_goal or "Full Stack Developer"
    skill_level = profile.skill_level or "Beginner"
    
    try:
        skills = json.loads(profile.skills) if profile.skills else []
    except (json.JSONDecodeError, TypeError):
        skills = []
    
    # Get assessment scores
    assessments = db.query(Assessment).filter(Assessment.user_id == current_user.id).all()
    scores = {}
    for a in assessments:
        if a.skill_name not in scores:
            scores[a.skill_name] = a.score
    
    # Delete existing roadmap and regenerate
    db.query(RoadmapTask).filter(
        RoadmapTask.user_id == current_user.id,
        RoadmapTask.career_goal == career_goal
    ).delete()
    
    # Generate new tasks
    tasks_data = generate_learning_roadmap(career_goal, skills, scores, skill_level)
    
    db_tasks = []
    for task in tasks_data:
        resources = task.get("resources", [])
        project_details = task.pop("project_details", None)
        
        # Merge project details into description if present
        description = task.get("task_description", "")
        if project_details:
            description += f"\n\nTechnologies: {', '.join(project_details.get('technologies', []))}"
            description += f"\nExpected Outcome: {project_details.get('outcome', '')}"
            description += f"\nDifficulty: {project_details.get('difficulty', '')}"
        
        db_task = RoadmapTask(
            user_id=current_user.id,
            career_goal=career_goal,
            skill_name=task["skill_name"],
            task_title=task["task_title"],
            task_description=description,
            week_number=task.get("week_number", 1),
            resources=json.dumps(resources),
            priority=task.get("priority", 2),
            estimated_hours=task.get("estimated_hours", 5),
            task_type=task.get("task_type", "learn"),
            is_completed=False,
        )
        db.add(db_task)
        db_tasks.append(db_task)
    
    db.commit()
    
    # Refresh and return
    for t in db_tasks:
        db.refresh(t)
    
    return {
        "career_goal": career_goal,
        "total_tasks": len(db_tasks),
        "message": f"Personalized roadmap generated for {career_goal}!",
        "tasks": [_serialize_task(t) for t in db_tasks],
    }


@router.get("/tasks")
def get_roadmap_tasks(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get all roadmap tasks for the current user."""
    tasks = (
        db.query(RoadmapTask)
        .filter(RoadmapTask.user_id == current_user.id)
        .order_by(RoadmapTask.week_number, RoadmapTask.priority)
        .all()
    )
    
    if not tasks:
        return {"tasks": [], "total": 0, "completed": 0, "progress_percentage": 0}
    
    completed = sum(1 for t in tasks if t.is_completed)
    
    # Group by week
    by_week = {}
    for task in tasks:
        week = task.week_number
        if week not in by_week:
            by_week[week] = []
        by_week[week].append(_serialize_task(task))
    
    return {
        "tasks": [_serialize_task(t) for t in tasks],
        "tasks_by_week": by_week,
        "total": len(tasks),
        "completed": completed,
        "progress_percentage": round(completed / len(tasks) * 100, 1),
    }


@router.patch("/tasks/{task_id}")
def update_task(
    task_id: int,
    update: TaskComplete,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Mark a task as completed or incomplete."""
    task = db.query(RoadmapTask).filter(
        RoadmapTask.id == task_id,
        RoadmapTask.user_id == current_user.id
    ).first()
    
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    task.is_completed = update.is_completed
    task.completed_at = datetime.utcnow() if update.is_completed else None
    db.commit()
    db.refresh(task)
    
    return {"message": "Task updated", "task": _serialize_task(task)}


@router.get("/progress")
def get_progress(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get overall learning progress stats."""
    tasks = db.query(RoadmapTask).filter(RoadmapTask.user_id == current_user.id).all()
    
    if not tasks:
        return {"total": 0, "completed": 0, "in_progress": 0, "percentage": 0}
    
    completed = [t for t in tasks if t.is_completed]
    by_type = {}
    for t in tasks:
        by_type.setdefault(t.task_type, {"total": 0, "completed": 0})
        by_type[t.task_type]["total"] += 1
        if t.is_completed:
            by_type[t.task_type]["completed"] += 1
    
    return {
        "total": len(tasks),
        "completed": len(completed),
        "in_progress": len(tasks) - len(completed),
        "percentage": round(len(completed) / len(tasks) * 100, 1),
        "by_type": by_type,
        "total_hours_completed": sum(t.estimated_hours for t in completed),
        "total_hours": sum(t.estimated_hours for t in tasks),
    }


def _serialize_task(task: RoadmapTask) -> dict:
    try:
        resources = json.loads(task.resources) if task.resources else []
    except (json.JSONDecodeError, TypeError):
        resources = []
    
    return {
        "id": task.id,
        "career_goal": task.career_goal,
        "skill_name": task.skill_name,
        "task_title": task.task_title,
        "task_description": task.task_description,
        "week_number": task.week_number,
        "resources": resources,
        "is_completed": task.is_completed,
        "priority": task.priority,
        "estimated_hours": task.estimated_hours,
        "task_type": task.task_type,
        "completed_at": task.completed_at,
        "created_at": task.created_at,
    }
