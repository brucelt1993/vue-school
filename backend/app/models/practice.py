"""
练习记录数据模型
"""
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text, Enum
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.core.database import Base
import enum

class PracticeMode(str, enum.Enum):
    """练习模式"""
    online = "online"
    pdf = "pdf"

class Practice(Base):
    """练习记录表"""
    __tablename__ = "practices"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True, index=True, comment="用户ID")
    mode = Column(Enum(PracticeMode), nullable=False, comment="练习模式")
    config = Column(Text, nullable=False, comment="题目配置(JSON)")
    questions = Column(Text, nullable=False, comment="题目内容(JSON)")
    total_questions = Column(Integer, nullable=False, comment="总题数")
    correct_count = Column(Integer, default=0, comment="正确题数")
    wrong_count = Column(Integer, default=0, comment="错误题数")
    score = Column(Integer, default=0, comment="得分")
    time_spent = Column(Integer, comment="用时(秒)")
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False, comment="创建时间")
    finished_at = Column(DateTime(timezone=True), comment="完成时间")

class Answer(Base):
    """答题记录表"""
    __tablename__ = "answers"

    id = Column(Integer, primary_key=True, index=True)
    practice_id = Column(Integer, ForeignKey("practices.id"), nullable=False, index=True, comment="练习ID")
    question_index = Column(Integer, nullable=False, comment="题目序号")
    question_content = Column(String(100), nullable=False, comment="题目内容")
    correct_answer = Column(String(50), nullable=False, comment="正确答案")
    user_answer = Column(String(50), comment="用户答案")
    is_correct = Column(Integer, default=0, comment="是否正确:0未作答,1正确,2错误")
    time_spent = Column(Integer, comment="答题用时(秒)")
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False, comment="答题时间")

class WrongQuestion(Base):
    """错题本表"""
    __tablename__ = "wrong_questions"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True, index=True, comment="用户ID")
    practice_id = Column(Integer, ForeignKey("practices.id"), nullable=False, comment="练习ID")
    question_content = Column(String(100), nullable=False, comment="题目内容")
    correct_answer = Column(String(50), nullable=False, comment="正确答案")
    wrong_answer = Column(String(50), nullable=False, comment="错误答案")
    wrong_count = Column(Integer, default=1, comment="错误次数")
    is_mastered = Column(Integer, default=0, comment="是否掌握:0未掌握,1已掌握")
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False, comment="创建时间")
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False, comment="更新时间")