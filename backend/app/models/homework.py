"""
作业批改数据模型
"""
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text, Enum
from sqlalchemy.sql import func
from app.core.database import Base
import enum


class HomeworkStatus(str, enum.Enum):
    """作业状态"""
    pending = "pending"  # 待批改
    processing = "processing"  # 批改中
    completed = "completed"  # 已完成
    failed = "failed"  # 批改失败


class Homework(Base):
    """作业记录表"""
    __tablename__ = "homeworks"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True, comment="用户ID")
    title = Column(String(200), comment="作业标题")
    image_url = Column(String(500), nullable=False, comment="作业图片路径")
    status = Column(Enum(HomeworkStatus), default=HomeworkStatus.pending, nullable=False, comment="批改状态")
    total_questions = Column(Integer, default=0, comment="总题数")
    correct_count = Column(Integer, default=0, comment="正确题数")
    wrong_count = Column(Integer, default=0, comment="错误题数")
    score = Column(Integer, comment="得分")
    ai_feedback = Column(Text, comment="AI总体评价(JSON)")
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False, comment="创建时间")
    completed_at = Column(DateTime(timezone=True), comment="批改完成时间")


class HomeworkQuestion(Base):
    """作业题目详情表"""
    __tablename__ = "homework_questions"

    id = Column(Integer, primary_key=True, index=True)
    homework_id = Column(Integer, ForeignKey("homeworks.id"), nullable=False, index=True, comment="作业ID")
    question_index = Column(Integer, nullable=False, comment="题目序号")
    question_content = Column(String(200), nullable=False, comment="题目内容")
    student_answer = Column(String(50), comment="学生答案")
    correct_answer = Column(String(50), nullable=False, comment="正确答案")
    is_correct = Column(Integer, default=0, comment="是否正确:0未判断,1正确,2错误")
    explanation = Column(Text, comment="AI讲解")
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False, comment="创建时间")
