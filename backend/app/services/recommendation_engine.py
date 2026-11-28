"""
SkillMap AI - Core Recommendation Engine
Implements intelligent skill gap analysis, career readiness scoring,
and personalized roadmap generation using rule-based AI algorithms.
"""

import json
from typing import List, Dict, Any, Optional, Tuple
from app.services.knowledge_base import (
    CAREER_SKILLS, ASSESSMENT_QUESTIONS, GENERIC_QUESTIONS,
    LEARNING_RESOURCES, PROJECT_RECOMMENDATIONS, ALL_SKILLS
)


def normalize_score(score: float) -> float:
    """Normalize a score to 0-100 range."""
    return max(0.0, min(100.0, score))


def get_skill_level_label(score: float) -> str:
    """Convert numeric score to level label."""
    if score >= 80:
        return "Advanced"
    elif score >= 50:
        return "Intermediate"
    else:
        return "Beginner"


def calculate_assessment_score(skill_name: str, answers: List[int]) -> Dict[str, Any]:
    """
    Score an assessment submission.
    Returns score (0-100), level, and per-question results.
    """
    questions = ASSESSMENT_QUESTIONS.get(skill_name, GENERIC_QUESTIONS)
    total_q = len(questions)
    correct = 0
    per_question = []

    for i, answer_idx in enumerate(answers):
        if i < total_q:
            q = questions[i]
            is_correct = (answer_idx == q["answer"])
            if is_correct:
                correct += 1
            per_question.append({
                "question_id": q["id"],
                "question": q["question"],
                "user_answer": answer_idx,
                "correct_answer": q["answer"],
                "is_correct": is_correct,
                "difficulty": q.get("difficulty", "intermediate"),
            })

    # Weight by difficulty: advanced=1.5x, intermediate=1.0x, beginner=0.75x
    weighted_score = 0.0
    total_weight = 0.0
    for pq in per_question:
        d = pq["difficulty"]
        w = 1.5 if d == "advanced" else (1.0 if d == "intermediate" else 0.75)
        total_weight += w
        if pq["is_correct"]:
            weighted_score += w

    score = (weighted_score / total_weight * 100) if total_weight > 0 else 0.0
    score = normalize_score(score)

    return {
        "score": round(score, 1),
        "level": get_skill_level_label(score),
        "correct_count": correct,
        "total_questions": total_q,
        "per_question_results": per_question,
    }


def get_assessment_questions(skill_name: str) -> List[Dict[str, Any]]:
    """Get assessment questions for a skill (without answers for client)."""
    questions = ASSESSMENT_QUESTIONS.get(skill_name, GENERIC_QUESTIONS)
    # Strip the answer before sending to frontend
    client_questions = []
    for q in questions:
        client_questions.append({
            "id": q["id"],
            "question": q["question"],
            "options": q["options"],
            "difficulty": q.get("difficulty", "intermediate"),
        })
    return client_questions


def analyze_skill_gap(
    career_goal: str,
    student_skills: List[str],
    assessment_scores: Dict[str, float],
    skill_level: str = "Beginner"
) -> Dict[str, Any]:
    """
    Core skill gap analysis algorithm.
    
    Args:
        career_goal: Target career path
        student_skills: List of skills the student has
        assessment_scores: Dict of skill_name -> score (0-100)
        skill_level: Self-reported skill level
    
    Returns:
        Comprehensive skill gap analysis
    """
    if career_goal not in CAREER_SKILLS:
        career_goal = list(CAREER_SKILLS.keys())[0]
    
    career_data = CAREER_SKILLS[career_goal]
    required = career_data["required_skills"]
    
    # Normalize student skills to lowercase for comparison
    student_skills_lower = {s.lower(): s for s in student_skills}
    
    existing_skills = []     # Skills student has + meets requirements
    missing_skills = []      # Skills student doesn't have at all
    improvement_needed = []  # Skills student has but below required level
    
    total_weight = sum(info["weight"] for info in required.values())
    weighted_score = 0.0
    
    for skill_name, skill_info in required.items():
        req_level = skill_info["min_level"]
        weight = skill_info["weight"]
        
        # Check if student has the skill (case-insensitive)
        has_skill = skill_name.lower() in student_skills_lower
        actual_skill = student_skills_lower.get(skill_name.lower(), skill_name)
        
        # Get assessed score or estimate from self-reported level
        if actual_skill in assessment_scores:
            current_score = assessment_scores[actual_skill]
        elif skill_name in assessment_scores:
            current_score = assessment_scores[skill_name]
        elif has_skill:
            # Estimate from self-reported level
            base = {"Beginner": 30, "Intermediate": 55, "Advanced": 80}.get(skill_level, 30)
            current_score = base
        else:
            current_score = 0.0
        
        gap = max(0, req_level - current_score)
        gap_percentage = (gap / req_level * 100) if req_level > 0 else 0
        
        skill_entry = {
            "skill_name": skill_name,
            "current_score": round(current_score, 1),
            "required_score": req_level,
            "gap": round(gap, 1),
            "gap_percentage": round(gap_percentage, 1),
            "weight": weight,
            "category": skill_info["category"],
            "current_level": get_skill_level_label(current_score),
            "has_skill": has_skill,
        }
        
        # Contribute to weighted score
        contribution = min(current_score, req_level) / req_level * weight
        weighted_score += contribution
        
        if not has_skill and current_score < 20:
            missing_skills.append(skill_entry)
        elif current_score < req_level * 0.7:
            improvement_needed.append(skill_entry)
        else:
            existing_skills.append(skill_entry)
    
    career_readiness = normalize_score(weighted_score / total_weight * 100)
    
    # Sort missing by weight (most important first)
    missing_skills.sort(key=lambda x: -x["weight"])
    improvement_needed.sort(key=lambda x: -x["gap"])
    existing_skills.sort(key=lambda x: -x["current_score"])
    
    # Overall skill gap %
    total_missing = len(missing_skills) + len(improvement_needed)
    total_required = len(required)
    gap_pct = round(total_missing / total_required * 100, 1) if total_required > 0 else 0
    
    return {
        "career_goal": career_goal,
        "career_description": career_data["description"],
        "career_readiness_score": round(career_readiness, 1),
        "skill_gap_percentage": gap_pct,
        "existing_skills": existing_skills,
        "missing_skills": missing_skills,
        "skills_to_improve": improvement_needed,
        "total_skills_required": total_required,
        "skills_met": len(existing_skills),
        "skills_missing": len(missing_skills),
        "skills_to_improve_count": len(improvement_needed),
        "avg_salary": career_data["avg_salary"],
        "job_growth": career_data["job_growth"],
        "top_companies": career_data["top_companies"],
    }


def generate_career_recommendations(
    student_skills: List[str],
    assessment_scores: Dict[str, float],
    skill_level: str,
    interests: List[str] = None
) -> List[Dict[str, Any]]:
    """
    Generate ranked career recommendations based on student profile.
    Uses weighted scoring algorithm considering skills match and interests.
    """
    recommendations = []
    interests = interests or []
    interests_lower = [i.lower() for i in interests]
    
    for career_name, career_data in CAREER_SKILLS.items():
        analysis = analyze_skill_gap(career_name, student_skills, assessment_scores, skill_level)
        readiness = analysis["career_readiness_score"]
        
        # Boost score if career aligns with interests
        interest_boost = 0
        career_keywords = career_name.lower().split()
        for interest in interests_lower:
            for keyword in career_keywords:
                if keyword in interest or interest in keyword:
                    interest_boost = 5
                    break
        
        # Skill match percentage
        matched_skills = [s["skill_name"] for s in analysis["existing_skills"]]
        total_required = analysis["total_skills_required"]
        match_pct = (len(matched_skills) / total_required * 100) if total_required > 0 else 0
        
        recommendations.append({
            "career": career_name,
            "description": career_data["description"],
            "readiness_score": round(readiness + interest_boost, 1),
            "match_percentage": round(match_pct, 1),
            "matching_skills": matched_skills[:8],
            "missing_skills": [s["skill_name"] for s in analysis["missing_skills"]][:5],
            "skills_to_improve": [s["skill_name"] for s in analysis["skills_to_improve"]][:5],
            "total_required": total_required,
            "skills_matched": len(matched_skills),
            "avg_salary": career_data["avg_salary"],
            "job_growth": career_data["job_growth"],
            "top_companies": career_data["top_companies"],
            "interest_aligned": interest_boost > 0,
            "recommendation_reason": _get_recommendation_reason(readiness, len(matched_skills), total_required),
        })
    
    # Sort by readiness score
    recommendations.sort(key=lambda x: -x["readiness_score"])
    return recommendations


def _get_recommendation_reason(readiness: float, matched: int, total: int) -> str:
    """Generate a human-readable reason for the recommendation."""
    pct = matched / total * 100 if total > 0 else 0
    if readiness >= 70:
        return f"Excellent fit! You already have {matched}/{total} required skills and strong proficiency."
    elif readiness >= 50:
        return f"Good match with {matched}/{total} skills. A few months of focused learning will make you job-ready."
    elif readiness >= 30:
        return f"You have {matched}/{total} skills. This is an achievable goal with 6-12 months of dedicated learning."
    else:
        return f"Ambitious goal! You have {matched}/{total} required skills. This path requires significant skill building."


def generate_learning_roadmap(
    career_goal: str,
    student_skills: List[str],
    assessment_scores: Dict[str, float],
    skill_level: str = "Beginner"
) -> List[Dict[str, Any]]:
    """
    Generate a personalized learning roadmap based on skill gaps.
    Returns ordered list of tasks with resources, timeline, and priorities.
    """
    analysis = analyze_skill_gap(career_goal, student_skills, assessment_scores, skill_level)
    
    tasks = []
    week = 1
    
    # Phase 1: Critical missing core skills (high weight, missing entirely)
    core_missing = [s for s in analysis["missing_skills"] if s["category"] == "core"]
    tool_missing = [s for s in analysis["missing_skills"] if s["category"] != "core"]
    critical_improve = [s for s in analysis["skills_to_improve"] if s["weight"] >= 7]
    other_improve = [s for s in analysis["skills_to_improve"] if s["weight"] < 7]
    
    all_tasks_data = core_missing + critical_improve + tool_missing + other_improve
    
    for skill_data in all_tasks_data:
        skill = skill_data["skill_name"]
        gap = skill_data["gap"]
        weight = skill_data["weight"]
        
        # Estimate hours needed based on gap
        hours_needed = int(gap * 0.8) + 10  # min 10 hours
        weeks_needed = max(1, hours_needed // 10)
        
        resources = LEARNING_RESOURCES.get(skill, [
            {
                "title": f"Search '{skill} tutorial' on YouTube",
                "url": f"https://www.youtube.com/results?search_query={skill.replace(' ', '+')}+tutorial",
                "type": "video", "free": True
            },
            {
                "title": f"Official {skill} Documentation",
                "url": f"https://www.google.com/search?q={skill.replace(' ', '+')}+official+documentation",
                "type": "docs", "free": True
            },
        ])
        
        # Learn task
        tasks.append({
            "skill_name": skill,
            "task_title": f"Learn {skill} Fundamentals",
            "task_description": f"Build a strong foundation in {skill}. Focus on core concepts, syntax, and best practices. Complete at least 2 tutorials.",
            "week_number": week,
            "task_type": "learn",
            "priority": 1 if weight >= 8 else (2 if weight >= 5 else 3),
            "estimated_hours": hours_needed // 2,
            "resources": resources[:3],
        })
        
        # Practice task
        tasks.append({
            "skill_name": skill,
            "task_title": f"Practice {skill} with Exercises",
            "task_description": f"Apply your {skill} knowledge through hands-on exercises and coding challenges. Complete 10+ exercises.",
            "week_number": week + 1,
            "task_type": "practice",
            "priority": 1 if weight >= 8 else (2 if weight >= 5 else 3),
            "estimated_hours": hours_needed // 3,
            "resources": [r for r in resources if r.get("type") in ("practice", "interactive")][:2],
        })
        
        week += weeks_needed
    
    # Phase 2: Mini-projects
    if career_goal in PROJECT_RECOMMENDATIONS:
        projects = PROJECT_RECOMMENDATIONS[career_goal]
        for i, proj in enumerate(projects[:2]):
            tasks.append({
                "skill_name": "Project",
                "task_title": f"Build: {proj['title']}",
                "task_description": proj["description"],
                "week_number": week + i * 2,
                "task_type": "project",
                "priority": 2,
                "estimated_hours": 20,
                "resources": [
                    {"title": f"Project Guide: {proj['title']}", "url": "#", "type": "guide", "free": True}
                ],
                "project_details": {
                    "technologies": proj["technologies"],
                    "skills_developed": proj["skills_developed"],
                    "outcome": proj["outcome"],
                    "difficulty": proj["difficulty"],
                },
            })
    
    return tasks


def get_overall_skill_score(assessment_scores: Dict[str, float], student_skills: List[str]) -> float:
    """Calculate overall skill score from assessments."""
    if not assessment_scores:
        return 0.0
    scores = list(assessment_scores.values())
    return round(sum(scores) / len(scores), 1)


def get_project_recommendations(
    career_goal: str,
    skill_level: str,
    student_skills: List[str]
) -> List[Dict[str, Any]]:
    """Get ranked project recommendations for a student."""
    projects = PROJECT_RECOMMENDATIONS.get(career_goal, [])
    
    # Also add generic projects from other careers that match student skills
    for career, career_projects in PROJECT_RECOMMENDATIONS.items():
        if career != career_goal:
            for proj in career_projects:
                skill_match = sum(1 for s in proj["skills_developed"] if s in student_skills)
                if skill_match >= 2 and len(projects) < 6:
                    if proj not in projects:
                        projects.append(proj)
    
    # Filter by difficulty based on student level
    difficulty_map = {"Beginner": ["Beginner"], "Intermediate": ["Beginner", "Intermediate"], "Advanced": ["Beginner", "Intermediate", "Advanced"]}
    allowed = difficulty_map.get(skill_level, ["Beginner", "Intermediate", "Advanced"])
    
    ranked = []
    for proj in projects:
        skill_match = sum(1 for s in proj.get("skills_developed", []) if s in student_skills)
        ranked.append({
            **proj,
            "skill_match_count": skill_match,
            "is_difficulty_appropriate": proj.get("difficulty", "Beginner") in allowed,
        })
    
    ranked.sort(key=lambda x: (-x["skill_match_count"], x.get("difficulty", "Beginner") not in allowed))
    return ranked[:6]
