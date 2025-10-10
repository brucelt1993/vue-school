"""
AI对话助教数据模式
"""
from typing import List, Optional
from pydantic import BaseModel
from datetime import datetime


class MessageBase(BaseModel):
    """消息基础模式"""
    role: str
    content: str


class MessageCreate(BaseModel):
    """创建消息请求"""
    message: str
    context: Optional[str] = None  # 对话上下文（如当前题目）


class MessageResponse(BaseModel):
    """消息响应"""
    id: int
    conversation_id: int
    role: str
    content: str
    created_at: datetime

    class Config:
        from_attributes = True


class ConversationResponse(BaseModel):
    """会话响应"""
    id: int
    user_id: int
    title: Optional[str]
    context: Optional[str]
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class ConversationDetailResponse(ConversationResponse):
    """会话详情响应（含消息列表）"""
    messages: List[MessageResponse]


class ChatRequest(BaseModel):
    """对话请求"""
    message: str
    conversation_id: Optional[int] = None  # 如果有则继续对话，否则创建新会话
    context: Optional[str] = None  # 对话上下文
