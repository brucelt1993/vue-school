"""
AI相关API路由
"""
from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field
import logging

from app.services.ai_tutor import ai_tutor

logger = logging.getLogger(__name__)

router = APIRouter()


class ExplainErrorRequest(BaseModel):
    """错题解析请求"""
    question: str = Field(..., description="题目内容", example="25 + 38")
    user_answer: str = Field(..., description="用户答案", example="53")
    correct_answer: str = Field(..., description="正确答案", example="63")
    grade: str = Field(default="grade1", description="年级", example="grade1")


class ExplainErrorResponse(BaseModel):
    """错题解析响应"""
    success: bool = Field(..., description="是否成功")
    explanation: str = Field(default="", description="AI解析内容")
    error: str = Field(default="", description="错误信息")


@router.post("/explain-error", response_model=ExplainErrorResponse)
async def explain_error(request: ExplainErrorRequest):
    """
    AI错题解析（非流式）

    根据题目、用户答案、正确答案，调用AI生成错题讲解
    """
    logger.info(f"收到AI错题解析请求 - 题目: {request.question}")

    try:
        result = ai_tutor.explain_error(
            question=request.question,
            user_answer=request.user_answer,
            correct_answer=request.correct_answer,
            grade=request.grade,
            stream=False
        )

        if not result["success"]:
            logger.warning(f"AI解析失败: {result['error']}")

        return ExplainErrorResponse(**result)

    except Exception as e:
        logger.error(f"AI错题解析异常: {e}")
        raise HTTPException(status_code=500, detail=f"服务器错误: {str(e)}")


@router.post("/explain-error-stream")
async def explain_error_stream(request: ExplainErrorRequest):
    """
    AI错题解析（流式输出）

    使用Server-Sent Events (SSE)逐步返回AI讲解内容
    """
    logger.info(f"收到AI错题解析请求（流式） - 题目: {request.question}")

    try:
        def event_generator():
            try:
                stream = ai_tutor.explain_error(
                    question=request.question,
                    user_answer=request.user_answer,
                    correct_answer=request.correct_answer,
                    grade=request.grade,
                    stream=True
                )

                for content in stream:
                    # SSE格式：data: {content}\n\n
                    yield f"data: {content}\n\n"

                # 发送结束标志
                yield "data: [DONE]\n\n"
            except Exception as e:
                logger.error(f"流式输出异常: {e}")
                yield f"data: ❌ 错误: {str(e)}\n\n"
                yield "data: [DONE]\n\n"

        return StreamingResponse(
            event_generator(),
            media_type="text/event-stream",
            headers={
                "Cache-Control": "no-cache",
                "Connection": "keep-alive",
                "X-Accel-Buffering": "no"  # 禁用nginx缓冲
            }
        )

    except Exception as e:
        logger.error(f"AI错题解析异常: {e}")
        raise HTTPException(status_code=500, detail=f"服务器错误: {str(e)}")


@router.get("/health")
async def ai_health():
    """
    检查AI服务健康状态
    """
    from app.core.config import settings

    is_configured = bool(settings.OPENAI_API_KEY)
    is_initialized = ai_tutor.client is not None

    return {
        "configured": is_configured,
        "initialized": is_initialized,
        "model": settings.OPENAI_MODEL,
        "base_url": settings.OPENAI_BASE_URL,
        "status": "healthy" if (is_configured and is_initialized) else "not_configured"
    }
