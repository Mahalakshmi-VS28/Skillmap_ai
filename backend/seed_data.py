"""
SkillMap AI - Demo Data Seeder
Creates realistic demo accounts and sample data for hackathon demonstrations.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import json
from datetime import datetime, timedelta
from app.database import SessionLocal, init_db
from app.models.user import User
from app.models.profile import StudentProfile
from app.models.assessment import Assessment
from app.models.roadmap import RoadmapTask
from app.core.security import get_password_hash
from app.services.recommendation_engine import (
    calculate_assessment_score,
    generate_learning_roadmap,
)


def seed_demo_data():
    init_db()
    db = SessionLocal()
    
    print("[*] Seeding demo data...")
    
    # ---- Demo Student 1: AI/ML Aspirant ----
    existing = db.query(User).filter(User.email == "demo@skillmap.ai").first()
    if existing:
        print("[+] Demo user already exists. Skipping seed.")
        db.close()
        return
    
    user1 = User(
        name="Arjun Kumar",
        email="demo@skillmap.ai",
        hashed_password=get_password_hash("demo1234"),
    )
    db.add(user1)
    db.flush()
    
    profile1 = StudentProfile(
        user_id=user1.id,
        education="B.Tech",
        department="Computer Science & Engineering",
        year_of_study="3rd Year",
        skills=json.dumps(["Python", "HTML/CSS", "JavaScript", "Git", "SQL"]),
        interests=json.dumps(["Machine Learning", "AI", "Data Science", "Automation"]),
        career_goal="AI/ML Engineer",
        skill_level="Intermediate",
        bio="Passionate CS student aiming to become an AI/ML Engineer. Love building projects!",
    )
    db.add(profile1)
    db.flush()
    
    # Assessments for demo user
    assessment_data = [
        ("Python", [0, 0, 1, 0, 2, 0, 0, 1]),         # Good Python score
        ("Machine Learning", [0, 0, 2, 0, 1, 0, 1, 1]),  # Basic ML
        ("SQL", [0, 1, 1, 1, 1, 1, 0, 0]),               # Moderate SQL
        ("JavaScript", [2, 0, 1, 1, 0, 0, 1, 1]),         # Basic JS
        ("Git", [0, 0, 0, 0, 0, 1, 0, 0]),                 # Good Git
    ]
    
    for skill, answers in assessment_data:
        result = calculate_assessment_score(skill, answers)
        a = Assessment(
            user_id=user1.id,
            skill_name=skill,
            score=result["score"],
            level=result["level"],
            answers=json.dumps(answers),
            results=json.dumps(result["per_question_results"]),
            taken_at=datetime.utcnow() - timedelta(days=2),
        )
        db.add(a)
    
    # Roadmap tasks
    skills = ["Python", "HTML/CSS", "JavaScript", "Git", "SQL"]
    scores = {
        "Python": 72.0, "Machine Learning": 35.0,
        "SQL": 60.0, "JavaScript": 45.0, "Git": 68.0
    }
    tasks_data = generate_learning_roadmap("AI/ML Engineer", skills, scores, "Intermediate")
    
    for i, task in enumerate(tasks_data[:12]):
        resources = task.get("resources", [])
        is_done = i < 3  # First 3 tasks completed
        db_task = RoadmapTask(
            user_id=user1.id,
            career_goal="AI/ML Engineer",
            skill_name=task["skill_name"],
            task_title=task["task_title"],
            task_description=task.get("task_description", ""),
            week_number=task.get("week_number", 1),
            resources=json.dumps(resources),
            priority=task.get("priority", 2),
            estimated_hours=task.get("estimated_hours", 5),
            task_type=task.get("task_type", "learn"),
            is_completed=is_done,
            completed_at=datetime.utcnow() - timedelta(days=1) if is_done else None,
        )
        db.add(db_task)
    
    # ---- Demo Student 2: Full Stack Developer ----
    user2 = User(
        name="Priya Sharma",
        email="demo2@skillmap.ai",
        hashed_password=get_password_hash("demo1234"),
    )
    db.add(user2)
    db.flush()
    
    profile2 = StudentProfile(
        user_id=user2.id,
        education="BCA",
        department="Computer Applications",
        year_of_study="2nd Year",
        skills=json.dumps(["HTML/CSS", "JavaScript", "React.js", "Git"]),
        interests=json.dumps(["Web Development", "UI/UX", "React", "Node.js"]),
        career_goal="Full Stack Developer",
        skill_level="Beginner",
        bio="Frontend enthusiast transitioning to full stack development.",
    )
    db.add(profile2)
    db.flush()
    
    for skill, answers in [("HTML/CSS", [0, 0, 1, 1, 1, 0, 1, 1]), ("JavaScript", [2, 0, 1, 1, 0, 0, 1, 1]), ("React.js", [0, 1, 0, 1, 0, 1, 0, 1])]:
        result = calculate_assessment_score(skill, answers)
        a = Assessment(
            user_id=user2.id,
            skill_name=skill,
            score=result["score"],
            level=result["level"],
            answers=json.dumps(answers),
            results=json.dumps(result["per_question_results"]),
            taken_at=datetime.utcnow() - timedelta(days=1),
        )
        db.add(a)
    
    db.commit()
    print("[+] Demo data seeded successfully!")
    print("\n[i] Demo Accounts:")
    print("   Email: demo@skillmap.ai  | Password: demo1234  | Career: AI/ML Engineer")
    print("   Email: demo2@skillmap.ai | Password: demo1234  | Career: Full Stack Developer")
    db.close()


if __name__ == "__main__":
    seed_demo_data()
