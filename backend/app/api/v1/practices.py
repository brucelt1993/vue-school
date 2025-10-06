"""
练习相关API
"""
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.practice import PracticeCreate, PracticeResponse, PracticeListResponse
from app.schemas.question import ApiResponse
from app.models.practice import Practice, Answer, WrongQuestion
from datetime import datetime
import json

router = APIRouter()

@router.post("/", response_model=dict)
async def create_practice(
    practice_data: PracticeCreate,
    db: Session = Depends(get_db)
):
    """
    创建练习记录

    Args:
        practice_data: 练习数据
        db: 数据库会话

    Returns:
        创建的练习记录
    """
    try:
        # 创建练习记录
        practice = Practice(
            user_id=None,  # 暂时不需要用户系统
            mode=practice_data.mode,
            config=json.dumps(practice_data.config, ensure_ascii=False),
            questions=json.dumps(practice_data.questions, ensure_ascii=False),
            total_questions=practice_data.total_questions,
            correct_count=practice_data.correct_count,
            wrong_count=practice_data.wrong_count,
            score=practice_data.score,
            time_spent=practice_data.time_spent,
            created_at=datetime.now(),
            finished_at=datetime.now()
        )

        db.add(practice)
        db.flush()  # 获取practice.id

        # 创建答题记录
        for answer_data in practice_data.answers:
            answer = Answer(
                practice_id=practice.id,
                question_index=answer_data.question_index,
                question_content=answer_data.question_content,
                correct_answer=answer_data.correct_answer,
                user_answer=answer_data.user_answer,
                is_correct=answer_data.is_correct,
                time_spent=answer_data.time_spent,
                created_at=datetime.now()
            )
            db.add(answer)

            # 如果答错了,添加到错题本
            if answer_data.is_correct == 2 and answer_data.user_answer:
                # 检查是否已存在相同错题
                existing = db.query(WrongQuestion).filter(
                    WrongQuestion.user_id == None,
                    WrongQuestion.question_content == answer_data.question_content
                ).first()

                if existing:
                    # 错误次数+1
                    existing.wrong_count += 1
                    existing.updated_at = datetime.now()
                else:
                    # 新增错题
                    wrong_q = WrongQuestion(
                        user_id=None,
                        practice_id=practice.id,
                        question_content=answer_data.question_content,
                        correct_answer=answer_data.correct_answer,
                        wrong_answer=answer_data.user_answer,
                        wrong_count=1,
                        is_mastered=0,
                        created_at=datetime.now(),
                        updated_at=datetime.now()
                    )
                    db.add(wrong_q)

        db.commit()
        db.refresh(practice)

        return ApiResponse(
            code=200,
            message="练习记录保存成功",
            data={
                "practice_id": practice.id,
                "score": practice.score,
                "accuracy_rate": round((practice.correct_count / practice.total_questions * 100), 2) if practice.total_questions > 0 else 0
            }
        ).model_dump()

    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"保存练习记录失败: {str(e)}")

@router.get("/", response_model=dict)
async def get_practices(
    page: int = 1,
    page_size: int = 10,
    db: Session = Depends(get_db)
):
    """
    获取练习记录列表

    Args:
        page: 页码
        page_size: 每页数量
        db: 数据库会话

    Returns:
        练习记录列表
    """
    try:
        # 查询总数
        total = db.query(Practice).count()

        # 分页查询
        offset = (page - 1) * page_size
        practices = db.query(Practice).order_by(
            Practice.created_at.desc()
        ).offset(offset).limit(page_size).all()

        # 转换为响应格式
        practice_list = []
        for p in practices:
            practice_list.append({
                "id": p.id,
                "mode": p.mode,
                "total_questions": p.total_questions,
                "correct_count": p.correct_count,
                "wrong_count": p.wrong_count,
                "score": p.score,
                "time_spent": p.time_spent,
                "created_at": p.created_at.isoformat() if p.created_at else None,
                "finished_at": p.finished_at.isoformat() if p.finished_at else None
            })

        return ApiResponse(
            code=200,
            message="success",
            data={
                "practices": practice_list,
                "total": total,
                "page": page,
                "page_size": page_size
            }
        ).model_dump()

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取练习记录失败: {str(e)}")

@router.get("/{practice_id}", response_model=dict)
async def get_practice_detail(
    practice_id: int,
    db: Session = Depends(get_db)
):
    """
    获取练习记录详情

    Args:
        practice_id: 练习ID
        db: 数据库会话

    Returns:
        练习记录详情
    """
    try:
        practice = db.query(Practice).filter(Practice.id == practice_id).first()
        if not practice:
            raise HTTPException(status_code=404, detail="练习记录不存在")

        # 获取答题记录
        answers = db.query(Answer).filter(Answer.practice_id == practice_id).all()

        return ApiResponse(
            code=200,
            message="success",
            data={
                "practice": {
                    "id": practice.id,
                    "mode": practice.mode,
                    "config": json.loads(practice.config) if practice.config else {},
                    "questions": json.loads(practice.questions) if practice.questions else [],
                    "total_questions": practice.total_questions,
                    "correct_count": practice.correct_count,
                    "wrong_count": practice.wrong_count,
                    "score": practice.score,
                    "time_spent": practice.time_spent,
                    "created_at": practice.created_at.isoformat() if practice.created_at else None,
                    "finished_at": practice.finished_at.isoformat() if practice.finished_at else None
                },
                "answers": [
                    {
                        "question_index": a.question_index,
                        "question_content": a.question_content,
                        "correct_answer": a.correct_answer,
                        "user_answer": a.user_answer,
                        "is_correct": a.is_correct,
                        "time_spent": a.time_spent
                    }
                    for a in answers
                ]
            }
        ).model_dump()

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取练习详情失败: {str(e)}")