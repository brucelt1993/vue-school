"""
试卷模型
"""
from sqlalchemy import Column, Integer, String, DateTime, Text, ForeignKey, JSON
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.core.database import Base


class Exam(Base):
    """试卷模型"""
    __tablename__ = "exams"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False, comment="试卷标题")
    grade = Column(String(20), nullable=False, comment="年级")
    total_score = Column(Integer, default=100, comment="总分")
    duration = Column(Integer, default=60, comment="考试时长(分钟)")
    config = Column(JSON, comment="试卷配置")
    questions = Column(JSON, comment="题目列表")
    pdf_path = Column(String(500), comment="PDF文件路径")

    # 关联用户
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    user = relationship("User", back_populates="exams")

    # 时间戳
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    def __repr__(self):
        return f"<Exam {self.title}>"
