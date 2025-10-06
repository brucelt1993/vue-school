"""
题目相关API
"""
from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse
from datetime import datetime
from pydantic import BaseModel
from pathlib import Path
from app.schemas.question import (
    QuestionConfig, ApiResponse, Question, Grade
)
from app.services.question_generator import question_generator
from app.services.answer_validator import answer_validator
from app.services.pdf_generator import pdf_generator
from app.config.grade_practices import GRADE_PRACTICE_MAP

router = APIRouter()

class ValidateRequest(BaseModel):
    """答案验证请求"""
    question: str
    answer: str

@router.post("/generate")
async def generate_questions(config: QuestionConfig):
    """
    生成题目

    Args:
        config: 题目配置

    Returns:
        生成的题目列表
    """
    try:
        # 使用题目生成服务生成题目
        questions = question_generator.generate(config)

        # 转换为字典格式
        questions_data = [q.model_dump() for q in questions]

        return ApiResponse(
            code=200,
            message="success",
            data={
                "questions": questions_data,
                "config": config.model_dump(),
                "generated_at": datetime.now().isoformat()
            }
        ).model_dump()

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"题目生成失败: {str(e)}")

@router.post("/validate")
async def validate_answer(request: ValidateRequest):
    """
    验证答案

    Args:
        request: 验证请求,包含题目和答案

    Returns:
        验证结果
    """
    try:
        result = answer_validator.validate(request.question, request.answer)

        return ApiResponse(
            code=200,
            message="success",
            data=result
        ).model_dump()

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"答案验证失败: {str(e)}")

@router.post("/export-pdf")
async def export_pdf(config: QuestionConfig):
    """
    导出PDF

    Args:
        config: 题目配置

    Returns:
        PDF文件路径和下载信息
    """
    try:
        # 生成题目
        questions = question_generator.generate(config)

        # 生成PDF
        pdf_path = pdf_generator.generate(questions, config)

        # 获取文件名
        filename = pdf_path.split("/")[-1] if "/" in pdf_path else pdf_path.split("\\")[-1]

        return ApiResponse(
            code=200,
            message="PDF生成成功",
            data={
                "pdf_path": pdf_path,
                "filename": filename,
                "download_url": f"/api/v1/questions/download-pdf/{filename}"
            }
        ).model_dump()

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"PDF导出失败: {str(e)}")

@router.get("/download-pdf/{filename}")
async def download_pdf(filename: str):
    """
    下载PDF文件

    Args:
        filename: PDF文件名

    Returns:
        PDF文件响应
    """
    try:
        pdf_path = Path("output/pdfs") / filename

        if not pdf_path.exists():
            raise HTTPException(status_code=404, detail="PDF文件不存在")

        return FileResponse(
            path=str(pdf_path),
            filename=filename,
            media_type="application/pdf"
        )

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"PDF下载失败: {str(e)}")

@router.get("/practices/{grade}")
async def get_grade_practices(grade: str):
    """
    获取指定年级的专项练习列表

    Args:
        grade: 年级 (grade1, grade2, ..., grade6)

    Returns:
        该年级可用的专项练习列表
    """
    try:
        # 验证年级是否有效
        if grade not in GRADE_PRACTICE_MAP:
            raise HTTPException(status_code=400, detail=f"无效的年级: {grade}")

        practices = GRADE_PRACTICE_MAP[grade]

        return ApiResponse(
            code=200,
            message="success",
            data={
                "grade": grade,
                "practices": practices
            }
        ).model_dump()

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取专项练习失败: {str(e)}")