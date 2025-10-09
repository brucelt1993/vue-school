"""
学习报告数据模型
"""
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text
from sqlalchemy.sql import func
from app.core.database import Base


class LearningReport(Base):
    """学习报告表"""
    __tablename__ = "learning_reports"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True, comment="用户ID")
    period = Column(String(20), nullable=False, comment="报告周期: week/month")
    start_date = Column(DateTime(timezone=True), nullable=False, comment="统计开始日期")
    end_date = Column(DateTime(timezone=True), nullable=False, comment="统计结束日期")

    # 统计数据
    total_practices = Column(Integer, default=0, comment="总练习次数")
    total_questions = Column(Integer, default=0, comment="总题目数")
    correct_count = Column(Integer, default=0, comment="正确题数")
    accuracy = Column(Integer, default=0, comment="准确率(%)")
    total_time_spent = Column(Integer, default=0, comment="总用时(秒)")

    # AI分析内容
    report_content = Column(Text, nullable=False, comment="报告内容(Markdown格式)")
    strengths = Column(Text, comment="优势知识点(JSON)")
    weaknesses = Column(Text, comment="薄弱环节(JSON)")
    suggestions = Column(Text, comment="学习建议(JSON)")

    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False, comment="创建时间")
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False, comment="更新时间")
