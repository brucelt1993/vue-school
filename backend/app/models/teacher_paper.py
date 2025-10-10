"""
教师试卷数据模型
"""
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text, Enum, JSON
from sqlalchemy.sql import func
from app.core.database import Base
import enum


class PaperDifficulty(str, enum.Enum):
    """试卷难度"""
    easy = "easy"  # 简单
    medium = "medium"  # 中等
    hard = "hard"  # 困难


class PaperStatus(str, enum.Enum):
    """试卷状态"""
    draft = "draft"  # 草稿
    published = "published"  # 已发布
    archived = "archived"  # 已归档


class TeacherPaper(Base):
    """教师试卷表"""
    __tablename__ = "teacher_papers"

    id = Column(Integer, primary_key=True, index=True)
    teacher_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True, comment="教师ID")
    title = Column(String(200), nullable=False, comment="试卷标题")
    description = Column(Text, comment="试卷描述")
    knowledge_points = Column(Text, nullable=False, comment="知识点（逗号分隔）")
    grade = Column(String(20), comment="年级")
    difficulty = Column(Enum(PaperDifficulty), default=PaperDifficulty.medium, comment="试卷难度")
    total_questions = Column(Integer, default=0, comment="总题数")
    total_score = Column(Integer, default=100, comment="总分")
    status = Column(Enum(PaperStatus), default=PaperStatus.draft, comment="试卷状态")
    questions_data = Column(JSON, comment="题目数据（JSON格式）")
    difficulty_distribution = Column(JSON, comment="难度分布配置（JSON）")
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False, comment="创建时间")
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False, comment="更新时间")


class PaperQuestion(Base):
    """试卷题目表"""
    __tablename__ = "paper_questions"

    id = Column(Integer, primary_key=True, index=True)
    paper_id = Column(Integer, ForeignKey("teacher_papers.id"), nullable=False, index=True, comment="试卷ID")
    question_number = Column(Integer, nullable=False, comment="题号")
    question_type = Column(String(50), nullable=False, comment="题目类型")
    question_content = Column(Text, nullable=False, comment="题目内容")
    answer = Column(String(200), nullable=False, comment="答案")
    explanation = Column(Text, comment="解析")
    difficulty = Column(Enum(PaperDifficulty), default=PaperDifficulty.medium, comment="题目难度")
    score = Column(Integer, default=1, comment="分值")
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False, comment="创建时间")
