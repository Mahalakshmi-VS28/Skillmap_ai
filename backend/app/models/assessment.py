from sqlalchemy import Column, Integer, String, ForeignKey, Text, DateTime, Float
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base


class Assessment(Base):
    __tablename__ = "assessments"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    skill_name = Column(String, nullable=False)
    score = Column(Float, default=0.0)         # 0-100
    level = Column(String, nullable=True)      # Beginner/Intermediate/Advanced
    answers = Column(Text, nullable=True)      # JSON: submitted answers
    results = Column(Text, nullable=True)      # JSON: per-question results
    taken_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="assessments")
