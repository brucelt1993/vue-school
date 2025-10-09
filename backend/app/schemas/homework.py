"""
作业批改相关的数据模式
"""
from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, List
from app.models.homework import HomeworkStatus


class HomeworkQuestionBase(BaseModel):
    """作业题目基础信息"""
    question_index: int = Field(..., description="题目序号")
    question_content: str = Field(..., description="题目内容")
    student_answer: Optional[str] = Field(None, description="学生答案")
    correct_answer: str = Field(..., description="正确答案")
    is_correct: int = Field(0, description="是否正确:0未判断,1正确,2错误")
    explanation: Optional[str] = Field(None, description="AI讲解")


class HomeworkQuestionResponse(HomeworkQuestionBase):
    """作业题目响应"""
    id: int
    homework_id: int
    created_at: datetime

    class Config:
        from_attributes = True


class HomeworkBase(BaseModel):
    """作业基础信息"""
    title: Optional[str] = Field(None, description="作业标题")


class HomeworkCreate(HomeworkBase):
    """创建作业请求"""
    pass


class HomeworkResponse(HomeworkBase):
    """作业响应"""
    id: int
    user_id: int
    image_url: str
    status: HomeworkStatus
    total_questions: int
    correct_count: int
    wrong_count: int
    score: Optional[int]
    ai_feedback: Optional[str]
    created_at: datetime
    completed_at: Optional[datetime]

    class Config:
        from_attributes = True


class HomeworkDetailResponse(HomeworkResponse):
    """作业详情响应(含题目列表)"""
    questions: List[HomeworkQuestionResponse] = []


class HomeworkCheckResult(BaseModel):
    """批改结果"""
    homework_id: int
    status: str
    total_questions: int
    correct_count: int
    wrong_count: int
    score: int
    ai_feedback: str
    questions: List[HomeworkQuestionResponse]
