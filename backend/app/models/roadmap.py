from sqlalchemy import Column, Integer, String, ForeignKey, Text, DateTime, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base


class RoadmapTask(Base):
    __tablename__ = "roadmap_tasks"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    career_goal = Column(String, nullable=False)
    skill_name = Column(String, nullable=False)
    task_title = Column(String, nullable=False)
    task_description = Column(Text, nullable=True)
    week_number = Column(Integer, default=1)
    resources = Column(Text, nullable=True)      # JSON: list of learning resources
    is_completed = Column(Boolean, default=False)
    priority = Column(Integer, default=1)        # 1=high, 2=medium, 3=low
    estimated_hours = Column(Integer, default=5)
    task_type = Column(String, default="learn")  # learn/practice/project
    completed_at = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="roadmap_tasks")
