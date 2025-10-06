"""
试卷相关API路由
"""
from fastapi import APIRouter, Depends, HTTPException, Response
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from typing import List
from pathlib import Path

from app.core.database import get_db
from app.schemas.exam import ExamCreate, ExamResponse, ExamListResponse
from app.schemas.question import ApiResponse
from app.models.exam import Exam
from app.models.user import User
from app.core.dependencies import get_current_user_optional
from app.services.exam_generator import exam_generator
from app.config.exam_templates import get_templates_by_grade, get_template_by_id

router = APIRouter()


@router.get("/templates/{grade}", response_model=ApiResponse)
async def get_exam_templates(grade: str):
    """
    获取指定年级的试卷模板
    """
    try:
        templates = get_templates_by_grade(grade)
        return ApiResponse(
            code=200,
            message="success",
            data={"templates": templates}
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取模板失败: {str(e)}")


@router.post("/preview", response_model=ApiResponse)
async def preview_exam(exam_create: ExamCreate):
    """
    预览试卷(生成题目但不保存)
    """
    try:
        config = exam_create.config

        # 确保所有section都有special_practice字段
        for section in config.sections:
            if not section.special_practice:
                section.special_practice = "none"

        # 生成题目
        questions = exam_generator.generate_questions(config)

        # 返回题目数据供前端预览
        return ApiResponse(
            code=200,
            message="预览生成成功",
            data={
                "config": config.model_dump(),
                "questions": [q.model_dump() for q in questions],
                "total_questions": len(questions)
            }
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"预览生成失败: {str(e)}")


@router.post("/generate", response_model=ApiResponse)
async def generate_exam(
    exam_create: ExamCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user_optional)
):
    """
    生成试卷
    """
    try:
        config = exam_create.config

        # 确保所有section都有special_practice字段
        for section in config.sections:
            if not section.special_practice:
                section.special_practice = "none"

        # 生成题目
        questions = exam_generator.generate_questions(config)

        # 生成PDF
        pdf_path = exam_generator.generate_pdf(config, questions)

        # 保存到数据库
        exam = Exam(
            title=config.title,
            grade=config.grade,
            total_score=config.total_score,
            duration=config.duration,
            config=config.model_dump(),
            questions=[q.model_dump() for q in questions],
            pdf_path=pdf_path,
            user_id=current_user.id if current_user else None
        )

        db.add(exam)
        db.commit()
        db.refresh(exam)

        return ApiResponse(
            code=200,
            message="试卷生成成功",
            data={
                "id": exam.id,
                "pdf_path": pdf_path,
                "total_questions": len(questions)
            }
        )

    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"试卷生成失败: {str(e)}")


@router.get("/list", response_model=ApiResponse)
async def get_exam_list(
    skip: int = 0,
    limit: int = 20,
    grade: str = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user_optional)
):
    """
    获取试卷列表
    """
    query = db.query(Exam)

    # 如果用户已登录,只显示该用户的试卷
    if current_user:
        query = query.filter(Exam.user_id == current_user.id)

    # 按年级筛选
    if grade:
        query = query.filter(Exam.grade == grade)

    # 排序并分页
    exams = query.order_by(Exam.created_at.desc()).offset(skip).limit(limit).all()
    total = query.count()

    exam_list = [
        ExamListResponse(
            id=exam.id,
            title=exam.title,
            grade=exam.grade,
            total_score=exam.total_score,
            duration=exam.duration,
            created_at=exam.created_at
        )
        for exam in exams
    ]

    return ApiResponse(
        code=200,
        message="success",
        data={
            "exams": [e.model_dump() for e in exam_list],
            "total": total
        }
    )


@router.get("/{exam_id}", response_model=ApiResponse)
async def get_exam_detail(
    exam_id: int,
    db: Session = Depends(get_db)
):
    """
    获取试卷详情
    """
    exam = db.query(Exam).filter(Exam.id == exam_id).first()
    if not exam:
        raise HTTPException(status_code=404, detail="试卷不存在")

    return ApiResponse(
        code=200,
        message="success",
        data={
            "id": exam.id,
            "title": exam.title,
            "grade": exam.grade,
            "total_score": exam.total_score,
            "duration": exam.duration,
            "config": exam.config,
            "questions": exam.questions,
            "pdf_path": exam.pdf_path,
            "created_at": exam.created_at.isoformat() if exam.created_at else None
        }
    )


@router.get("/{exam_id}/download")
async def download_exam_pdf(
    exam_id: int,
    db: Session = Depends(get_db)
):
    """
    下载试卷PDF
    """
    exam = db.query(Exam).filter(Exam.id == exam_id).first()
    if not exam:
        raise HTTPException(status_code=404, detail="试卷不存在")

    if not exam.pdf_path or not Path(exam.pdf_path).exists():
        raise HTTPException(status_code=404, detail="PDF文件不存在")

    return FileResponse(
        path=exam.pdf_path,
        filename=f"{exam.title}.pdf",
        media_type="application/pdf"
    )


@router.delete("/{exam_id}", response_model=ApiResponse)
async def delete_exam(
    exam_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user_optional)
):
    """
    删除试卷
    """
    exam = db.query(Exam).filter(Exam.id == exam_id).first()
    if not exam:
        raise HTTPException(status_code=404, detail="试卷不存在")

    # 检查权限
    if current_user and exam.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="无权删除该试卷")

    # 删除PDF文件
    if exam.pdf_path and Path(exam.pdf_path).exists():
        try:
            Path(exam.pdf_path).unlink()
        except Exception as e:
            print(f"删除PDF文件失败: {e}")

    db.delete(exam)
    db.commit()

    return ApiResponse(
        code=200,
        message="试卷删除成功",
        data=None
    )
