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


@router.post("/generate-report")
async def generate_learning_report(
    period: str,
    current_user: dict = None
):
    """
    生成学习报告

    Args:
        period: 报告周期 (week/month)
        current_user: 当前用户信息（从依赖注入获取）
    """
    from sqlalchemy.orm import Session
    from app.core.dependencies import get_db
    from app.models.practice import Practice, WrongQuestion
    from app.models.learning_report import LearningReport
    from datetime import datetime, timedelta
    import json

    logger.info(f"收到学习报告生成请求 - 周期: {period}")

    try:
        # 获取数据库会话
        from app.core.database import SessionLocal
        db = SessionLocal()

        try:
            # 计算时间范围
            end_date = datetime.now()
            if period == "week":
                start_date = end_date - timedelta(days=7)
            elif period == "month":
                start_date = end_date - timedelta(days=30)
            else:
                raise HTTPException(status_code=400, detail="无效的周期参数，仅支持 week 或 month")

            # 查询练习记录
            practices = db.query(Practice).filter(
                Practice.created_at >= start_date,
                Practice.created_at <= end_date
            ).all()

            # 查询错题记录
            wrong_questions = db.query(WrongQuestion).filter(
                WrongQuestion.created_at >= start_date,
                WrongQuestion.created_at <= end_date,
                WrongQuestion.is_mastered == 0
            ).all()

            if not practices:
                return {
                    "code": 400,
                    "message": "该时间段内没有练习记录，无法生成报告",
                    "data": None
                }

            # 转换为字典格式
            practices_data = [
                {
                    "total_questions": p.total_questions,
                    "correct_count": p.correct_count,
                    "time_spent": p.time_spent or 0,
                    "created_at": p.created_at.isoformat() if p.created_at else ""
                }
                for p in practices
            ]

            wrong_questions_data = [
                {
                    "question_content": wq.question_content,
                    "correct_answer": wq.correct_answer,
                    "wrong_answer": wq.wrong_answer,
                    "wrong_count": wq.wrong_count
                }
                for wq in wrong_questions
            ]

            # 调用AI生成报告
            result = ai_tutor.generate_learning_report(
                period=period,
                practices=practices_data,
                wrong_questions=wrong_questions_data,
                grade="grade1"  # 可以从用户信息中获取
            )

            if not result["success"]:
                logger.warning(f"AI报告生成失败: {result['error']}")
                return {
                    "code": 500,
                    "message": result["error"],
                    "data": None
                }

            # 统计数据
            total_practices = len(practices)
            total_questions = sum(p.total_questions for p in practices)
            correct_count = sum(p.correct_count for p in practices)
            accuracy = int((correct_count / total_questions * 100)) if total_questions > 0 else 0
            total_time_spent = sum(p.time_spent or 0 for p in practices)

            # 保存报告到数据库
            report = LearningReport(
                user_id=1,  # 可以从current_user获取
                period=period,
                start_date=start_date,
                end_date=end_date,
                total_practices=total_practices,
                total_questions=total_questions,
                correct_count=correct_count,
                accuracy=accuracy,
                total_time_spent=total_time_spent,
                report_content=result["report_content"],
                strengths=json.dumps(result["strengths"], ensure_ascii=False),
                weaknesses=json.dumps(result["weaknesses"], ensure_ascii=False),
                suggestions=json.dumps(result["suggestions"], ensure_ascii=False)
            )

            db.add(report)
            db.commit()
            db.refresh(report)

            logger.info(f"学习报告生成成功 - ID: {report.id}")

            return {
                "code": 200,
                "message": "报告生成成功",
                "data": {
                    "id": report.id,
                    "period": report.period,
                    "start_date": report.start_date.isoformat(),
                    "end_date": report.end_date.isoformat(),
                    "total_practices": report.total_practices,
                    "total_questions": report.total_questions,
                    "correct_count": report.correct_count,
                    "accuracy": report.accuracy,
                    "total_time_spent": report.total_time_spent,
                    "report_content": report.report_content,
                    "strengths": json.loads(report.strengths) if report.strengths else [],
                    "weaknesses": json.loads(report.weaknesses) if report.weaknesses else [],
                    "suggestions": json.loads(report.suggestions) if report.suggestions else [],
                    "created_at": report.created_at.isoformat()
                }
            }

        finally:
            db.close()

    except Exception as e:
        logger.error(f"学习报告生成异常: {e}")
        raise HTTPException(status_code=500, detail=f"服务器错误: {str(e)}")


@router.get("/reports")
async def get_learning_reports(
    limit: int = 10,
    current_user: dict = None
):
    """
    获取学习报告列表

    Args:
        limit: 返回数量限制
        current_user: 当前用户信息
    """
    from app.core.database import SessionLocal
    from app.models.learning_report import LearningReport
    import json

    logger.info(f"获取学习报告列表 - 限制: {limit}")

    try:
        db = SessionLocal()

        try:
            # 查询报告列表
            reports = db.query(LearningReport).order_by(
                LearningReport.created_at.desc()
            ).limit(limit).all()

            reports_data = [
                {
                    "id": r.id,
                    "period": r.period,
                    "start_date": r.start_date.isoformat(),
                    "end_date": r.end_date.isoformat(),
                    "total_practices": r.total_practices,
                    "total_questions": r.total_questions,
                    "correct_count": r.correct_count,
                    "accuracy": r.accuracy,
                    "total_time_spent": r.total_time_spent,
                    "report_content": r.report_content,
                    "strengths": json.loads(r.strengths) if r.strengths else [],
                    "weaknesses": json.loads(r.weaknesses) if r.weaknesses else [],
                    "suggestions": json.loads(r.suggestions) if r.suggestions else [],
                    "created_at": r.created_at.isoformat()
                }
                for r in reports
            ]

            return {
                "code": 200,
                "message": "获取成功",
                "data": {
                    "reports": reports_data,
                    "total": len(reports_data)
                }
            }

        finally:
            db.close()

    except Exception as e:
        logger.error(f"获取报告列表异常: {e}")
        raise HTTPException(status_code=500, detail=f"服务器错误: {str(e)}")


@router.get("/reports/{report_id}")
async def get_learning_report(
    report_id: int,
    current_user: dict = None
):
    """
    获取单个学习报告详情

    Args:
        report_id: 报告ID
        current_user: 当前用户信息
    """
    from app.core.database import SessionLocal
    from app.models.learning_report import LearningReport
    import json

    logger.info(f"获取学习报告详情 - ID: {report_id}")

    try:
        db = SessionLocal()

        try:
            report = db.query(LearningReport).filter(
                LearningReport.id == report_id
            ).first()

            if not report:
                raise HTTPException(status_code=404, detail="报告不存在")

            return {
                "code": 200,
                "message": "获取成功",
                "data": {
                    "id": report.id,
                    "period": report.period,
                    "start_date": report.start_date.isoformat(),
                    "end_date": report.end_date.isoformat(),
                    "total_practices": report.total_practices,
                    "total_questions": report.total_questions,
                    "correct_count": report.correct_count,
                    "accuracy": report.accuracy,
                    "total_time_spent": report.total_time_spent,
                    "report_content": report.report_content,
                    "strengths": json.loads(report.strengths) if report.strengths else [],
                    "weaknesses": json.loads(report.weaknesses) if report.weaknesses else [],
                    "suggestions": json.loads(report.suggestions) if report.suggestions else [],
                    "created_at": report.created_at.isoformat()
                }
            }

        finally:
            db.close()

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"获取报告详情异常: {e}")
        raise HTTPException(status_code=500, detail=f"服务器错误: {str(e)}")
