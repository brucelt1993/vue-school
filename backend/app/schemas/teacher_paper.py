"""
教师试卷数据模式
"""
from typing import List, Optional, Dict, Any
from pydantic import BaseModel
from datetime import datetime


class DifficultyDistribution(BaseModel):
    """难度分布配置"""
    easy: int = 30  # 简单题百分比
    medium: int = 50  # 中等题百分比
    hard: int = 20  # 困难题百分比


class GeneratePaperRequest(BaseModel):
    """生成试卷请求"""
    title: str
    description: Optional[str] = None
    knowledge_points: str  # 知识点，逗号分隔
    grade: str  # 年级：一年级、二年级等
    total_questions: int = 20  # 总题数
    total_score: int = 100  # 总分
    difficulty: str = "medium"  # 试卷整体难度
    difficulty_distribution: Optional[DifficultyDistribution] = None  # 难度分布


class PaperQuestionResponse(BaseModel):
    """试卷题目响应"""
    id: int
    paper_id: int
    question_number: int
    question_type: str
    question_content: str
    answer: str
    explanation: Optional[str]
    difficulty: str
    score: int
    created_at: datetime

    class Config:
        from_attributes = True


class TeacherPaperResponse(BaseModel):
    """教师试卷响应"""
    id: int
    teacher_id: int
    title: str
    description: Optional[str]
    knowledge_points: str
    grade: Optional[str]
    difficulty: str
    total_questions: int
    total_score: int
    status: str
    questions_data: Optional[Dict[str, Any]]
    difficulty_distribution: Optional[Dict[str, Any]]
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class TeacherPaperDetailResponse(TeacherPaperResponse):
    """教师试卷详情响应（含题目列表）"""
    questions: List[PaperQuestionResponse]


class UpdatePaperStatusRequest(BaseModel):
    """更新试卷状态请求"""
    status: str  # draft/published/archived
