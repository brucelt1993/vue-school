"""
AI对话助教API
"""
import logging
from typing import List
from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
from sqlalchemy import desc

from app.core.database import get_db
from app.core.dependencies import get_current_user
from app.models.user import User
from app.models.chat import ChatConversation, ChatMessage, MessageRole
from app.schemas.chat import (
    ChatRequest,
    ConversationResponse,
    ConversationDetailResponse,
    MessageResponse
)
from app.services.ai_chat import ai_chat_service

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/chat", tags=["AI对话助教"])


@router.post("/stream", summary="流式对话")
async def chat_stream(
    request: ChatRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    与AI助教进行流式对话

    - **message**: 用户消息
    - **conversation_id**: 会话ID（可选，如果提供则继续对话）
    - **context**: 对话上下文（可选，如当前题目）

    返回Server-Sent Events流式响应
    """
    try:
        # 获取或创建会话
        if request.conversation_id:
            conversation = db.query(ChatConversation).filter(
                ChatConversation.id == request.conversation_id,
                ChatConversation.user_id == current_user.id
            ).first()
            if not conversation:
                raise HTTPException(status_code=404, detail="会话不存在")
        else:
            # 创建新会话
            conversation = ChatConversation(
                user_id=current_user.id,
                title=request.message[:50],  # 用前50个字符作为标题
                context=request.context
            )
            db.add(conversation)
            db.commit()
            db.refresh(conversation)

        # 保存用户消息
        user_message = ChatMessage(
            conversation_id=conversation.id,
            role=MessageRole.user,
            content=request.message
        )
        db.add(user_message)
        db.commit()

        # 获取历史消息（最近10条）
        history_messages = db.query(ChatMessage).filter(
            ChatMessage.conversation_id == conversation.id
        ).order_by(desc(ChatMessage.created_at)).limit(10).all()
        history_messages.reverse()  # 按时间正序

        # 转换为对话历史格式
        history = [
            {"role": msg.role, "content": msg.content}
            for msg in history_messages[:-1]  # 排除刚添加的用户消息
        ]

        # 生成流式响应
        async def generate():
            """生成SSE流"""
            assistant_response = ""

            try:
                # 流式获取AI回复
                async for chunk in ai_chat_service.chat_stream(
                    message=request.message,
                    history=history,
                    context=request.context
                ):
                    assistant_response += chunk
                    # 发送SSE格式数据
                    yield f"data: {chunk}\n\n"

                # 保存AI回复
                assistant_message = ChatMessage(
                    conversation_id=conversation.id,
                    role=MessageRole.assistant,
                    content=assistant_response
                )
                db.add(assistant_message)
                db.commit()

                # 发送结束标记（包含会话ID）
                yield f"data: [DONE:{conversation.id}]\n\n"

            except Exception as e:
                logger.error(f"流式对话失败: {str(e)}")
                yield f"data: [ERROR:{str(e)}]\n\n"

        return StreamingResponse(
            generate(),
            media_type="text/event-stream",
            headers={
                "Cache-Control": "no-cache",
                "Connection": "keep-alive",
                "X-Accel-Buffering": "no"  # 禁用nginx缓冲
            }
        )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"对话失败: {str(e)}")
        raise HTTPException(status_code=500, detail=f"对话失败: {str(e)}")


@router.get("/conversations", response_model=List[ConversationResponse], summary="获取对话列表")
async def get_conversations(
    skip: int = 0,
    limit: int = 20,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """获取当前用户的对话列表"""
    try:
        conversations = db.query(ChatConversation).filter(
            ChatConversation.user_id == current_user.id
        ).order_by(desc(ChatConversation.updated_at)).offset(skip).limit(limit).all()

        return conversations

    except Exception as e:
        logger.error(f"获取对话列表失败: {str(e)}")
        raise HTTPException(status_code=500, detail=f"获取失败: {str(e)}")


@router.get("/conversations/{conversation_id}", response_model=ConversationDetailResponse, summary="获取对话详情")
async def get_conversation_detail(
    conversation_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """获取对话详情（含消息列表）"""
    try:
        conversation = db.query(ChatConversation).filter(
            ChatConversation.id == conversation_id,
            ChatConversation.user_id == current_user.id
        ).first()

        if not conversation:
            raise HTTPException(status_code=404, detail="会话不存在")

        # 获取消息列表
        messages = db.query(ChatMessage).filter(
            ChatMessage.conversation_id == conversation_id
        ).order_by(ChatMessage.created_at).all()

        return ConversationDetailResponse(
            id=conversation.id,
            user_id=conversation.user_id,
            title=conversation.title,
            context=conversation.context,
            created_at=conversation.created_at,
            updated_at=conversation.updated_at,
            messages=messages
        )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"获取对话详情失败: {str(e)}")
        raise HTTPException(status_code=500, detail=f"获取失败: {str(e)}")


@router.delete("/conversations/{conversation_id}", summary="删除对话")
async def delete_conversation(
    conversation_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """删除对话及其所有消息"""
    try:
        conversation = db.query(ChatConversation).filter(
            ChatConversation.id == conversation_id,
            ChatConversation.user_id == current_user.id
        ).first()

        if not conversation:
            raise HTTPException(status_code=404, detail="会话不存在")

        # 删除所有消息
        db.query(ChatMessage).filter(
            ChatMessage.conversation_id == conversation_id
        ).delete()

        # 删除会话
        db.delete(conversation)
        db.commit()

        return {"message": "删除成功"}

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"删除对话失败: {str(e)}")
        db.rollback()
        raise HTTPException(status_code=500, detail=f"删除失败: {str(e)}")
