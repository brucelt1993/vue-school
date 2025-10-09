"""
作业批改相关API
"""
import os
import logging
from typing import List
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from sqlalchemy.orm import Session
from sqlalchemy import desc

from app.core.database import get_db
from app.core.dependencies import get_current_user
from app.models.user import User
from app.models.homework import Homework, HomeworkQuestion, HomeworkStatus
from app.schemas.homework import (
    HomeworkCreate,
    HomeworkResponse,
    HomeworkDetailResponse,
    HomeworkCheckResult
)
from app.services.homework_checker import homework_checker

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/homework", tags=["作业批改"])

# 配置上传目录
UPLOAD_DIR = "data/uploads/homework"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post("/upload", response_model=HomeworkResponse, summary="上传作业图片")
async def upload_homework(
    file: UploadFile = File(..., description="作业图片文件"),
    title: str = Form(None, description="作业标题"),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    上传作业图片,创建作业记录

    - **file**: 作业图片 (jpg/png/jpeg)
    - **title**: 作业标题(可选)
    """
    try:
        # 验证文件类型
        if not file.content_type.startswith('image/'):
            raise HTTPException(status_code=400, detail="只支持图片文件")

        # 生成文件名
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{current_user.id}_{timestamp}_{file.filename}"
        file_path = os.path.join(UPLOAD_DIR, filename)

        # 保存文件
        with open(file_path, "wb") as f:
            content = await file.read()
            f.write(content)

        logger.info(f"用户 {current_user.id} 上传作业: {filename}")

        # 创建作业记录
        homework = Homework(
            user_id=current_user.id,
            title=title or f"作业 {timestamp}",
            image_url=file_path,
            status=HomeworkStatus.pending
        )
        db.add(homework)
        db.commit()
        db.refresh(homework)

        logger.info(f"作业记录创建成功: ID={homework.id}")

        return homework

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"上传作业失败: {str(e)}")
        db.rollback()
        raise HTTPException(status_code=500, detail=f"上传失败: {str(e)}")


@router.post("/{homework_id}/check", response_model=HomeworkCheckResult, summary="批改作业")
async def check_homework(
    homework_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    使用AI批改作业

    - **homework_id**: 作业ID
    """
    try:
        # 查询作业记录
        homework = db.query(Homework).filter(
            Homework.id == homework_id,
            Homework.user_id == current_user.id
        ).first()

        if not homework:
            raise HTTPException(status_code=404, detail="作业不存在")

        if homework.status == HomeworkStatus.completed:
            raise HTTPException(status_code=400, detail="作业已批改,请勿重复提交")

        # 更新状态为批改中
        homework.status = HomeworkStatus.processing
        db.commit()

        logger.info(f"开始批改作业: ID={homework_id}")

        try:
            # 调用AI批改服务
            result = await homework_checker.check_homework(homework.image_url)

            # 更新作业记录
            homework.status = HomeworkStatus.completed
            homework.total_questions = result['total_questions']
            homework.correct_count = result['correct_count']
            homework.wrong_count = result['wrong_count']
            homework.score = result['score']
            homework.ai_feedback = result['ai_feedback']
            homework.completed_at = datetime.now()

            # 保存题目详情
            for q in result['questions']:
                question = HomeworkQuestion(
                    homework_id=homework.id,
                    question_index=q['question_index'],
                    question_content=q['question_content'],
                    student_answer=q['student_answer'],
                    correct_answer=q['correct_answer'],
                    is_correct=q['is_correct'],
                    explanation=q['explanation']
                )
                db.add(question)

            db.commit()
            db.refresh(homework)

            logger.info(f"作业批改完成: ID={homework_id}, 得分={homework.score}")

            # 查询题目列表
            questions = db.query(HomeworkQuestion).filter(
                HomeworkQuestion.homework_id == homework_id
            ).order_by(HomeworkQuestion.question_index).all()

            return HomeworkCheckResult(
                homework_id=homework.id,
                status="completed",
                total_questions=homework.total_questions,
                correct_count=homework.correct_count,
                wrong_count=homework.wrong_count,
                score=homework.score,
                ai_feedback=homework.ai_feedback,
                questions=questions
            )

        except ValueError as e:
            # AI批改失败
            homework.status = HomeworkStatus.failed
            db.commit()
            logger.error(f"作业批改失败: {str(e)}")
            raise HTTPException(status_code=400, detail=str(e))

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"批改作业异常: {str(e)}")
        db.rollback()
        raise HTTPException(status_code=500, detail=f"批改失败: {str(e)}")


@router.get("/list", response_model=List[HomeworkResponse], summary="获取作业列表")
async def get_homework_list(
    skip: int = 0,
    limit: int = 20,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    获取当前用户的作业列表

    - **skip**: 跳过数量
    - **limit**: 返回数量
    """
    try:
        homeworks = db.query(Homework).filter(
            Homework.user_id == current_user.id
        ).order_by(desc(Homework.created_at)).offset(skip).limit(limit).all()

        return homeworks

    except Exception as e:
        logger.error(f"获取作业列表失败: {str(e)}")
        raise HTTPException(status_code=500, detail=f"获取失败: {str(e)}")


@router.get("/{homework_id}", response_model=HomeworkDetailResponse, summary="获取作业详情")
async def get_homework_detail(
    homework_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    获取作业详情(含题目列表)

    - **homework_id**: 作业ID
    """
    try:
        # 查询作业记录
        homework = db.query(Homework).filter(
            Homework.id == homework_id,
            Homework.user_id == current_user.id
        ).first()

        if not homework:
            raise HTTPException(status_code=404, detail="作业不存在")

        # 查询题目列表
        questions = db.query(HomeworkQuestion).filter(
            HomeworkQuestion.homework_id == homework_id
        ).order_by(HomeworkQuestion.question_index).all()

        # 构造响应
        return HomeworkDetailResponse(
            id=homework.id,
            user_id=homework.user_id,
            title=homework.title,
            image_url=homework.image_url,
            status=homework.status,
            total_questions=homework.total_questions,
            correct_count=homework.correct_count,
            wrong_count=homework.wrong_count,
            score=homework.score,
            ai_feedback=homework.ai_feedback,
            created_at=homework.created_at,
            completed_at=homework.completed_at,
            questions=questions
        )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"获取作业详情失败: {str(e)}")
        raise HTTPException(status_code=500, detail=f"获取失败: {str(e)}")


@router.delete("/{homework_id}", summary="删除作业")
async def delete_homework(
    homework_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    删除作业记录

    - **homework_id**: 作业ID
    """
    try:
        # 查询作业记录
        homework = db.query(Homework).filter(
            Homework.id == homework_id,
            Homework.user_id == current_user.id
        ).first()

        if not homework:
            raise HTTPException(status_code=404, detail="作业不存在")

        # 删除图片文件
        if os.path.exists(homework.image_url):
            os.remove(homework.image_url)

        # 删除题目记录
        db.query(HomeworkQuestion).filter(
            HomeworkQuestion.homework_id == homework_id
        ).delete()

        # 删除作业记录
        db.delete(homework)
        db.commit()

        logger.info(f"作业删除成功: ID={homework_id}")

        return {"message": "删除成功"}

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"删除作业失败: {str(e)}")
        db.rollback()
        raise HTTPException(status_code=500, detail=f"删除失败: {str(e)}")
