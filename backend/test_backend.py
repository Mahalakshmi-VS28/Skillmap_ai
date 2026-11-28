"""
Comprehensive test script for SkillMap AI backend API.
Verifies all endpoints: Auth, Profile, Assessment, Analysis, Roadmap, Dashboard.
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_all():
    print("\n--- Running Backend Tests ---")
    
    # 1. Health check
    res = client.get("/health")
    assert res.status_code == 200, f"Health check failed: {res.text}"
    print("[PASS] 1. /health endpoint is operational")

    # 2. Login with demo account
    res = client.post("/api/auth/login/json", json={"email": "demo@skillmap.ai", "password": "demo1234"})
    assert res.status_code == 200, f"Login failed: {res.text}"
    token = res.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    print("[PASS] 2. /api/auth/login/json succeeded, JWT acquired")

    # 3. Auth Me
    res = client.get("/api/auth/me", headers=headers)
    assert res.status_code == 200, f"Auth me failed: {res.text}"
    print(f"[PASS] 3. /api/auth/me user is {res.json()['name']}")

    # 4. Profile
    res = client.get("/api/profile/me", headers=headers)
    assert res.status_code == 200, f"Profile get failed: {res.text}"
    profile = res.json()
    print(f"[PASS] 4. /api/profile/me retrieved (Career: {profile['career_goal']}, Skills: {len(profile['skills'])})")

    # 5. Skills list & Careers list
    res_skills = client.get("/api/profile/skills-list")
    assert res_skills.status_code == 200 and len(res_skills.json()["skills"]) > 10
    res_careers = client.get("/api/profile/careers-list")
    assert res_careers.status_code == 200 and len(res_careers.json()["careers"]) >= 5
    print(f"[PASS] 5. /api/profile/skills-list & careers-list retrieved ({len(res_careers.json()['careers'])} careers)")

    # 6. Assessment questions
    res = client.get("/api/assessment/questions/Python", headers=headers)
    assert res.status_code == 200 and len(res.json()["questions"]) > 0
    print(f"[PASS] 6. /api/assessment/questions/Python returned {len(res.json()['questions'])} questions")

    # 7. Assessment submit
    res = client.post("/api/assessment/submit", headers=headers, json={
        "skill_name": "Python",
        "answers": [0, 0, 1, 0, 2, 0, 0, 1]
    })
    assert res.status_code == 200
    print(f"[PASS] 7. /api/assessment/submit scored {res.json()['score']}% ({res.json()['level']})")

    # 8. Skill gap analysis
    res = client.get("/api/analysis/skill-gap", headers=headers)
    assert res.status_code == 200
    gap_data = res.json()
    print(f"[PASS] 8. /api/analysis/skill-gap: Readiness {gap_data['career_readiness_score']}%, Gap {gap_data['skill_gap_percentage']}%")

    # 9. Career recommendations
    res = client.get("/api/analysis/career-recommendations", headers=headers)
    assert res.status_code == 200
    recs = res.json()["recommendations"]
    print(f"[PASS] 9. /api/analysis/career-recommendations returned {len(recs)} ranked paths")

    # 10. Project recommendations
    res = client.get("/api/analysis/projects", headers=headers)
    assert res.status_code == 200
    projects = res.json()["projects"]
    print(f"[PASS] 10. /api/analysis/projects returned {len(projects)} projects")

    # 11. Roadmap tasks
    res = client.get("/api/roadmap/tasks", headers=headers)
    assert res.status_code == 200
    tasks = res.json()["tasks"]
    print(f"[PASS] 11. /api/roadmap/tasks returned {len(tasks)} tasks (Completed: {res.json()['completed']})")

    # 12. Dashboard stats
    res = client.get("/api/dashboard/stats", headers=headers)
    assert res.status_code == 200
    stats = res.json()
    print(f"[PASS] 12. /api/dashboard/stats: Readiness {stats['metrics']['career_readiness']}%, Tasks: {stats['metrics']['roadmap_total']}")

    print("\n[ALL BACKEND TESTS PASSED SUCCESSFULLY!]\n")

if __name__ == "__main__":
    test_all()
