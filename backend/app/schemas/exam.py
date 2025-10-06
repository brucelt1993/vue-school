"""
试卷相关的数据模式
"""
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime
from app.schemas.question import Question


class ExamConfig(BaseModel):
    """试卷配置"""
    grade: str = Field(..., description="年级")
    title: str = Field(default="数学练习试卷", description="试卷标题")
    total_score: int = Field(default=100, description="总分")
    duration: int = Field(default=60, description="考试时长(分钟)")
    layout_type: str = Field(default="single", description="排版类型: single(单列), double(双列), compact(紧凑)")

    # 题型配置
    sections: List["ExamSection"] = Field(..., description="试卷题型配置")


class ExamSection(BaseModel):
    """试卷章节/题型"""
    title: str = Field(..., description="题型标题,如:填空题、选择题、计算题")
    total_questions: int = Field(..., description="题目数量")
    score_per_question: float = Field(..., description="每题分数")
    special_practice: Optional[str] = Field(None, description="专项练习类型")
    operation_type: str = Field(default="addition", description="运算类型")
    number_range: str = Field(default="within20", description="数值范围")
    question_format: str = Field(default="horizontal", description="题目格式")


class ExamCreate(BaseModel):
    """创建试卷请求"""
    config: ExamConfig


class ExamResponse(BaseModel):
    """试卷响应"""
    id: int
    title: str
    grade: str
    total_score: int
    duration: int
    config: dict
    questions: List[Question]
    pdf_path: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True


class ExamListResponse(BaseModel):
    """试卷列表响应"""
    id: int
    title: str
    grade: str
    total_score: int
    duration: int
    created_at: datetime

    class Config:
        from_attributes = True
