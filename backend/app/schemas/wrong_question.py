"""
错题本数据模式
"""
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class WrongQuestionResponse(BaseModel):
    """错题响应"""
    id: int
    question_content: str
    correct_answer: str
    wrong_answer: str
    wrong_count: int
    is_mastered: int
    created_at: datetime
    updated_at: datetime

class WrongQuestionListResponse(BaseModel):
    """错题列表响应"""
    wrong_questions: list[WrongQuestionResponse]
    total: int
    page: int
    page_size: int

class WrongQuestionUpdate(BaseModel):
    """更新错题"""
    is_mastered: int = Field(..., description="是否掌握: 0未掌握, 1已掌握")