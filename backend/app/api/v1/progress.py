"""
学习进度相关API
"""
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func, desc
from app.core.database import get_db
from app.schemas.question import ApiResponse
from app.models.practice import Practice
from datetime import datetime, timedelta

router = APIRouter()

@router.get("/overview", response_model=dict)
async def get_progress_overview(
    db: Session = Depends(get_db)
):
    """
    获取学习进度概览
    """
    try:
        # 总练习次数
        total_practices = db.query(Practice).count()

        # 总题目数
        total_questions = db.query(func.sum(Practice.total_questions)).scalar() or 0

        # 总正确题数
        total_correct = db.query(func.sum(Practice.correct_count)).scalar() or 0

        # 平均准确率
        avg_accuracy = round((total_correct / total_questions * 100), 2) if total_questions > 0 else 0

        # 总用时(分钟)
        total_time = db.query(func.sum(Practice.time_spent)).scalar() or 0
        total_time_minutes = round(total_time / 60, 1)

        # 最近7天练习次数
        seven_days_ago = datetime.now() - timedelta(days=7)
        recent_practices = db.query(Practice).filter(
            Practice.created_at >= seven_days_ago
        ).count()

        return ApiResponse(
            code=200,
            message="success",
            data={
                "total_practices": total_practices,
                "total_questions": total_questions,
                "total_correct": total_correct,
                "avg_accuracy": avg_accuracy,
                "total_time_minutes": total_time_minutes,
                "recent_practices": recent_practices
            }
        ).model_dump()

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取进度概览失败: {str(e)}")

@router.get("/trend", response_model=dict)
async def get_progress_trend(
    days: int = 7,
    db: Session = Depends(get_db)
):
    """
    获取学习趋势数据
    """
    try:
        start_date = datetime.now() - timedelta(days=days)

        # 按日期分组统计
        practices = db.query(Practice).filter(
            Practice.created_at >= start_date
        ).all()

        # 构建日期数据
        trend_data = {}
        for i in range(days):
            date = (datetime.now() - timedelta(days=days-i-1)).date()
            trend_data[str(date)] = {
                "date": str(date),
                "practice_count": 0,
                "question_count": 0,
                "correct_count": 0,
                "accuracy": 0
            }

        # 填充数据
        for p in practices:
            date_str = str(p.created_at.date())
            if date_str in trend_data:
                trend_data[date_str]["practice_count"] += 1
                trend_data[date_str]["question_count"] += p.total_questions
                trend_data[date_str]["correct_count"] += p.correct_count

        # 计算准确率
        for date_str in trend_data:
            data = trend_data[date_str]
            if data["question_count"] > 0:
                data["accuracy"] = round((data["correct_count"] / data["question_count"] * 100), 2)

        return ApiResponse(
            code=200,
            message="success",
            data={
                "trend": list(trend_data.values())
            }
        ).model_dump()

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取学习趋势失败: {str(e)}")

@router.get("/recent", response_model=dict)
async def get_recent_practices(
    limit: int = 10,
    db: Session = Depends(get_db)
):
    """
    获取最近的练习记录
    """
    try:
        practices = db.query(Practice).order_by(
            desc(Practice.created_at)
        ).limit(limit).all()

        practice_list = []
        for p in practices:
            practice_list.append({
                "id": p.id,
                "mode": p.mode,
                "total_questions": p.total_questions,
                "correct_count": p.correct_count,
                "wrong_count": p.wrong_count,
                "score": p.score,
                "accuracy": round((p.correct_count / p.total_questions * 100), 2) if p.total_questions > 0 else 0,
                "time_spent": p.time_spent,
                "created_at": p.created_at.isoformat() if p.created_at else None
            })

        return ApiResponse(
            code=200,
            message="success",
            data={"practices": practice_list}
        ).model_dump()

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取最近练习失败: {str(e)}")