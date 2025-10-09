"""
错题本相关API
"""
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.core.database import get_db
from app.schemas.question import ApiResponse
from app.schemas.wrong_question import WrongQuestionUpdate
from app.models.practice import WrongQuestion
from app.services.ai_tutor import ai_tutor

router = APIRouter()

@router.get("/", response_model=dict)
async def get_wrong_questions(
    page: int = 1,
    page_size: int = 10,
    is_mastered: int = None,
    db: Session = Depends(get_db)
):
    """
    获取错题列表

    Args:
        page: 页码
        page_size: 每页数量
        is_mastered: 是否已掌握筛选 (0: 未掌握, 1: 已掌握, None: 全部)
        db: 数据库会话

    Returns:
        错题列表
    """
    try:
        # 构建查询
        query = db.query(WrongQuestion)

        # 筛选条件
        if is_mastered is not None:
            query = query.filter(WrongQuestion.is_mastered == is_mastered)

        # 查询总数
        total = query.count()

        # 分页查询
        offset = (page - 1) * page_size
        wrong_questions = query.order_by(
            WrongQuestion.wrong_count.desc(),
            WrongQuestion.updated_at.desc()
        ).offset(offset).limit(page_size).all()

        # 转换为响应格式
        question_list = []
        for wq in wrong_questions:
            question_list.append({
                "id": wq.id,
                "question_content": wq.question_content,
                "correct_answer": wq.correct_answer,
                "wrong_answer": wq.wrong_answer,
                "wrong_count": wq.wrong_count,
                "is_mastered": wq.is_mastered,
                "created_at": wq.created_at.isoformat() if wq.created_at else None,
                "updated_at": wq.updated_at.isoformat() if wq.updated_at else None
            })

        return ApiResponse(
            code=200,
            message="success",
            data={
                "wrong_questions": question_list,
                "total": total,
                "page": page,
                "page_size": page_size
            }
        ).model_dump()

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取错题列表失败: {str(e)}")

@router.get("/stats", response_model=dict)
async def get_wrong_question_stats(
    db: Session = Depends(get_db)
):
    """
    获取错题统计信息

    Returns:
        错题统计数据
    """
    try:
        # 总错题数
        total = db.query(WrongQuestion).count()

        # 未掌握数量
        not_mastered = db.query(WrongQuestion).filter(
            WrongQuestion.is_mastered == 0
        ).count()

        # 已掌握数量
        mastered = db.query(WrongQuestion).filter(
            WrongQuestion.is_mastered == 1
        ).count()

        # 最常错的题目 (Top 5)
        most_wrong = db.query(
            WrongQuestion.question_content,
            WrongQuestion.wrong_count
        ).order_by(
            WrongQuestion.wrong_count.desc()
        ).limit(5).all()

        return ApiResponse(
            code=200,
            message="success",
            data={
                "total": total,
                "not_mastered": not_mastered,
                "mastered": mastered,
                "mastery_rate": round((mastered / total * 100), 2) if total > 0 else 0,
                "most_wrong": [
                    {"question": q[0], "count": q[1]}
                    for q in most_wrong
                ]
            }
        ).model_dump()

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取错题统计失败: {str(e)}")

@router.patch("/{question_id}", response_model=dict)
async def update_wrong_question(
    question_id: int,
    update_data: WrongQuestionUpdate,
    db: Session = Depends(get_db)
):
    """
    更新错题状态

    Args:
        question_id: 错题ID
        update_data: 更新数据
        db: 数据库会话

    Returns:
        更新结果
    """
    try:
        wrong_question = db.query(WrongQuestion).filter(
            WrongQuestion.id == question_id
        ).first()

        if not wrong_question:
            raise HTTPException(status_code=404, detail="错题不存在")

        # 更新掌握状态
        wrong_question.is_mastered = update_data.is_mastered

        db.commit()
        db.refresh(wrong_question)

        return ApiResponse(
            code=200,
            message="更新成功",
            data={
                "id": wrong_question.id,
                "is_mastered": wrong_question.is_mastered
            }
        ).model_dump()

    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"更新错题失败: {str(e)}")

@router.delete("/{question_id}", response_model=dict)
async def delete_wrong_question(
    question_id: int,
    db: Session = Depends(get_db)
):
    """
    删除错题

    Args:
        question_id: 错题ID
        db: 数据库会话

    Returns:
        删除结果
    """
    try:
        wrong_question = db.query(WrongQuestion).filter(
            WrongQuestion.id == question_id
        ).first()

        if not wrong_question:
            raise HTTPException(status_code=404, detail="错题不存在")

        db.delete(wrong_question)
        db.commit()

        return ApiResponse(
            code=200,
            message="删除成功",
            data={"id": question_id}
        ).model_dump()

    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"删除错题失败: {str(e)}")

@router.post("/recommend", response_model=dict)
async def get_practice_recommendations(
    grade: str = "grade1",
    limit: int = 10,
    db: Session = Depends(get_db)
):
    """
    基于错题分析，获取AI智能推荐的练习

    Args:
        grade: 年级
        limit: 分析的错题数量上限
        db: 数据库会话

    Returns:
        AI推荐的练习配置
    """
    try:
        # 获取未掌握的错题（按错误次数排序）
        wrong_questions = db.query(WrongQuestion).filter(
            WrongQuestion.is_mastered == 0
        ).order_by(
            WrongQuestion.wrong_count.desc(),
            WrongQuestion.updated_at.desc()
        ).limit(limit).all()

        if not wrong_questions:
            return ApiResponse(
                code=200,
                message="暂无错题，无需推荐",
                data={
                    "success": True,
                    "recommendations": [],
                    "summary": "你还没有错题记录，继续保持！"
                }
            ).model_dump()

        # 转换为AI服务需要的格式
        wrong_questions_data = []
        for wq in wrong_questions:
            wrong_questions_data.append({
                "question_content": wq.question_content,
                "correct_answer": wq.correct_answer,
                "wrong_answer": wq.wrong_answer,
                "wrong_count": wq.wrong_count
            })

        # 调用AI服务获取推荐
        result = ai_tutor.recommend_practice(wrong_questions_data, grade)

        if not result["success"]:
            raise HTTPException(status_code=500, detail=result["error"])

        return ApiResponse(
            code=200,
            message="推荐成功",
            data=result
        ).model_dump()

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取推荐失败: {str(e)}")