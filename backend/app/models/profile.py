from sqlalchemy import Column, Integer, String, ForeignKey, Text, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base


class StudentProfile(Base):
    __tablename__ = "student_profiles"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True, nullable=False)
    education = Column(String, nullable=True)      # e.g. "B.Tech", "MCA"
    department = Column(String, nullable=True)     # e.g. "Computer Science"
    year_of_study = Column(String, nullable=True)  # e.g. "3rd Year"
    skills = Column(Text, nullable=True)           # JSON list of skills
    interests = Column(Text, nullable=True)        # JSON list of interests
    career_goal = Column(String, nullable=True)    # e.g. "AI/ML Engineer"
    skill_level = Column(String, nullable=True)    # Beginner/Intermediate/Advanced
    bio = Column(Text, nullable=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    user = relationship("User", back_populates="profile")
