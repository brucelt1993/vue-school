"""
学习报告相关的Pydantic模型
"""
from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, List


class GenerateReportRequest(BaseModel):
    """生成报告请求"""
    period: str = Field(..., description="报告周期", example="week")

    class Config:
        json_schema_extra = {
            "example": {
                "period": "week"
            }
        }


class WeaknessItem(BaseModel):
    """薄弱点项"""
    type: str = Field(..., description="薄弱点类型")
    description: str = Field(..., description="问题描述")
    count: int = Field(..., description="错误次数")


class StrengthItem(BaseModel):
    """优势项"""
    type: str = Field(..., description="知识点类型")
    description: str = Field(..., description="描述")
    accuracy: int = Field(..., description="准确率")


class SuggestionItem(BaseModel):
    """建议项"""
    title: str = Field(..., description="建议标题")
    content: str = Field(..., description="建议内容")


class LearningReportResponse(BaseModel):
    """学习报告响应"""
    id: int
    period: str
    start_date: datetime
    end_date: datetime
    total_practices: int
    total_questions: int
    correct_count: int
    accuracy: int
    total_time_spent: int
    report_content: str
    strengths: Optional[List[StrengthItem]] = None
    weaknesses: Optional[List[WeaknessItem]] = None
    suggestions: Optional[List[SuggestionItem]] = None
    created_at: datetime

    class Config:
        from_attributes = True


class GenerateReportResponse(BaseModel):
    """生成报告响应"""
    success: bool = Field(..., description="是否成功")
    report: Optional[LearningReportResponse] = Field(None, description="报告数据")
    error: str = Field(default="", description="错误信息")


class ReportListResponse(BaseModel):
    """报告列表响应"""
    reports: List[LearningReportResponse]
    total: int
