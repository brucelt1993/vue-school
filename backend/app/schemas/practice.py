"""
练习记录数据模式
"""
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

class AnswerRecord(BaseModel):
    """答题记录"""
    question_index: int
    question_content: str
    correct_answer: str
    user_answer: Optional[str] = None
    is_correct: int = Field(0, description="0:未作答, 1:正确, 2:错误")
    time_spent: Optional[int] = None  # 秒

class PracticeCreate(BaseModel):
    """创建练习记录"""
    mode: str = Field(..., description="练习模式: online/pdf")
    config: dict = Field(..., description="题目配置")
    questions: List[dict] = Field(..., description="题目列表")
    answers: List[AnswerRecord] = Field(..., description="答题记录")
    total_questions: int
    correct_count: int
    wrong_count: int
    score: int
    time_spent: int  # 总用时(秒)

class PracticeResponse(BaseModel):
    """练习记录响应"""
    id: int
    user_id: Optional[int] = None
    mode: str
    total_questions: int
    correct_count: int
    wrong_count: int
    score: int
    time_spent: int
    created_at: datetime
    finished_at: Optional[datetime] = None

class PracticeListResponse(BaseModel):
    """练习记录列表响应"""
    practices: List[PracticeResponse]
    total: int
    page: int
    page_size: int