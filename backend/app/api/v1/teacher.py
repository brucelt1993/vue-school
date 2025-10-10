"""
教师端API - AI出题助手
"""
import logging
from typing import List
from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from sqlalchemy import desc

from app.core.database import get_db
from app.core.dependencies import get_current_user
from app.models.user import User, UserRole
from app.models.teacher_paper import TeacherPaper, PaperQuestion, PaperStatus
from app.schemas.teacher_paper import (
    GeneratePaperRequest,
    TeacherPaperResponse,
    TeacherPaperDetailResponse,
    UpdatePaperStatusRequest
)
from app.services.ai_paper_generator import ai_paper_generator
from app.services.pdf_generator import pdf_generator

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/teacher", tags=["教师端-AI出题助手"])


def verify_teacher(current_user: User = Depends(get_current_user)) -> User:
    """验证是否为教师用户"""
    if current_user.role != UserRole.teacher:
        raise HTTPException(status_code=403, detail="只有教师用户才能访问此功能")
    return current_user


@router.post("/papers/generate", response_model=TeacherPaperResponse, summary="AI生成试卷")
async def generate_paper(
    request: GeneratePaperRequest,
    current_user: User = Depends(verify_teacher),
    db: Session = Depends(get_db)
):
    """
    使用AI生成试卷

    - **title**: 试卷标题
    - **knowledge_points**: 知识点（逗号分隔）
    - **grade**: 年级
    - **total_questions**: 总题数
    - **total_score**: 总分
    - **difficulty**: 整体难度（easy/medium/hard）
    - **difficulty_distribution**: 难度分布配置（可选）
    """
    try:
        logger.info(f"教师 {current_user.id} 开始生成试卷: {request.title}")

        # 准备难度分布
        diff_dist = None
        if request.difficulty_distribution:
            diff_dist = {
                "easy": request.difficulty_distribution.easy,
                "medium": request.difficulty_distribution.medium,
                "hard": request.difficulty_distribution.hard
            }

        # 调用AI生成试卷
        result = ai_paper_generator.generate_paper(
            knowledge_points=request.knowledge_points,
            grade=request.grade,
            total_questions=request.total_questions,
            difficulty=request.difficulty,
            difficulty_distribution=diff_dist
        )

        # 创建试卷记录
        paper = TeacherPaper(
            teacher_id=current_user.id,
            title=request.title,
            description=request.description,
            knowledge_points=request.knowledge_points,
            grade=request.grade,
            difficulty=request.difficulty,
            total_questions=len(result.get('questions', [])),
            total_score=request.total_score,
            status=PaperStatus.draft,
            questions_data=result,
            difficulty_distribution=diff_dist
        )
        db.add(paper)
        db.commit()
        db.refresh(paper)

        # 保存题目详情
        for q in result.get('questions', []):
            question = PaperQuestion(
                paper_id=paper.id,
                question_number=q.get('number', 0),
                question_type=q.get('type', ''),
                question_content=q.get('content', ''),
                answer=q.get('answer', ''),
                explanation=q.get('explanation', ''),
                difficulty=q.get('difficulty', 'medium'),
                score=q.get('score', 5)
            )
            db.add(question)

        db.commit()

        logger.info(f"试卷生成成功: ID={paper.id}, 题数={paper.total_questions}")

        return paper

    except ValueError as e:
        logger.error(f"生成试卷失败: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"生成试卷异常: {str(e)}")
        db.rollback()
        raise HTTPException(status_code=500, detail=f"生成失败: {str(e)}")


@router.get("/papers", response_model=List[TeacherPaperResponse], summary="获取试卷列表")
async def get_papers(
    skip: int = 0,
    limit: int = 20,
    status: str = None,
    current_user: User = Depends(verify_teacher),
    db: Session = Depends(get_db)
):
    """
    获取当前教师的试卷列表

    - **skip**: 跳过数量
    - **limit**: 返回数量
    - **status**: 试卷状态筛选（可选）
    """
    try:
        query = db.query(TeacherPaper).filter(
            TeacherPaper.teacher_id == current_user.id
        )

        if status:
            query = query.filter(TeacherPaper.status == status)

        papers = query.order_by(desc(TeacherPaper.created_at)).offset(skip).limit(limit).all()

        return papers

    except Exception as e:
        logger.error(f"获取试卷列表失败: {str(e)}")
        raise HTTPException(status_code=500, detail=f"获取失败: {str(e)}")


@router.get("/papers/{paper_id}", response_model=TeacherPaperDetailResponse, summary="获取试卷详情")
async def get_paper_detail(
    paper_id: int,
    current_user: User = Depends(verify_teacher),
    db: Session = Depends(get_db)
):
    """获取试卷详情（含题目列表）"""
    try:
        paper = db.query(TeacherPaper).filter(
            TeacherPaper.id == paper_id,
            TeacherPaper.teacher_id == current_user.id
        ).first()

        if not paper:
            raise HTTPException(status_code=404, detail="试卷不存在")

        # 获取题目列表
        questions = db.query(PaperQuestion).filter(
            PaperQuestion.paper_id == paper_id
        ).order_by(PaperQuestion.question_number).all()

        return TeacherPaperDetailResponse(
            id=paper.id,
            teacher_id=paper.teacher_id,
            title=paper.title,
            description=paper.description,
            knowledge_points=paper.knowledge_points,
            grade=paper.grade,
            difficulty=paper.difficulty,
            total_questions=paper.total_questions,
            total_score=paper.total_score,
            status=paper.status,
            questions_data=paper.questions_data,
            difficulty_distribution=paper.difficulty_distribution,
            created_at=paper.created_at,
            updated_at=paper.updated_at,
            questions=questions
        )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"获取试卷详情失败: {str(e)}")
        raise HTTPException(status_code=500, detail=f"获取失败: {str(e)}")


@router.patch("/papers/{paper_id}/status", response_model=TeacherPaperResponse, summary="更新试卷状态")
async def update_paper_status(
    paper_id: int,
    request: UpdatePaperStatusRequest,
    current_user: User = Depends(verify_teacher),
    db: Session = Depends(get_db)
):
    """更新试卷状态（发布/归档）"""
    try:
        paper = db.query(TeacherPaper).filter(
            TeacherPaper.id == paper_id,
            TeacherPaper.teacher_id == current_user.id
        ).first()

        if not paper:
            raise HTTPException(status_code=404, detail="试卷不存在")

        paper.status = request.status
        db.commit()
        db.refresh(paper)

        return paper

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"更新试卷状态失败: {str(e)}")
        db.rollback()
        raise HTTPException(status_code=500, detail=f"更新失败: {str(e)}")


@router.delete("/papers/{paper_id}", summary="删除试卷")
async def delete_paper(
    paper_id: int,
    current_user: User = Depends(verify_teacher),
    db: Session = Depends(get_db)
):
    """删除试卷及其所有题目"""
    try:
        paper = db.query(TeacherPaper).filter(
            TeacherPaper.id == paper_id,
            TeacherPaper.teacher_id == current_user.id
        ).first()

        if not paper:
            raise HTTPException(status_code=404, detail="试卷不存在")

        # 删除所有题目
        db.query(PaperQuestion).filter(
            PaperQuestion.paper_id == paper_id
        ).delete()

        # 删除试卷
        db.delete(paper)
        db.commit()

        return {"message": "删除成功"}

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"删除试卷失败: {str(e)}")
        db.rollback()
        raise HTTPException(status_code=500, detail=f"删除失败: {str(e)}")


@router.get("/papers/{paper_id}/export", summary="导出试卷PDF")
async def export_paper_pdf(
    paper_id: int,
    current_user: User = Depends(verify_teacher),
    db: Session = Depends(get_db)
):
    """导出试卷为PDF文件"""
    try:
        # 获取试卷信息
        paper = db.query(TeacherPaper).filter(
            TeacherPaper.id == paper_id,
            TeacherPaper.teacher_id == current_user.id
        ).first()

        if not paper:
            raise HTTPException(status_code=404, detail="试卷不存在")

        # 获取题目列表
        questions = db.query(PaperQuestion).filter(
            PaperQuestion.paper_id == paper_id
        ).order_by(PaperQuestion.question_number).all()

        # 准备试卷数据
        paper_data = {
            'id': paper.id,
            'title': paper.title,
            'description': paper.description,
            'grade': paper.grade,
            'knowledge_points': paper.knowledge_points,
            'total_questions': paper.total_questions,
            'total_score': paper.total_score
        }

        # 准备题目数据
        questions_data = []
        for q in questions:
            questions_data.append({
                'question_number': q.question_number,
                'question_type': q.question_type,
                'question_content': q.question_content,
                'answer': q.answer,
                'explanation': q.explanation,
                'difficulty': q.difficulty,
                'score': q.score
            })

        # 生成PDF
        pdf_path = pdf_generator.generate_teacher_paper(paper_data, questions_data)

        logger.info(f"试卷PDF生成成功: {pdf_path}")

        # 返回文件
        return FileResponse(
            path=pdf_path,
            filename=f"{paper.title}.pdf",
            media_type="application/pdf"
        )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"导出试卷PDF失败: {str(e)}")
        raise HTTPException(status_code=500, detail=f"导出失败: {str(e)}")
