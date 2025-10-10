"""
FastAPI 主应用入口
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.v1 import auth, users, questions, practices, wrong_questions, progress, exams, ai, homework, chat, teacher
from app.core.config import settings

app = FastAPI(
    title=settings.PROJECT_NAME,
    description="数学练习生成器 API",
    version="1.0.0"
)

# CORS配置
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 临时允许所有来源用于调试
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(auth.router, prefix="/api/v1/auth", tags=["认证"])
app.include_router(users.router, prefix="/api/v1/users", tags=["用户"])
app.include_router(questions.router, prefix="/api/v1/questions", tags=["题目"])
app.include_router(practices.router, prefix="/api/v1/practices", tags=["练习"])
app.include_router(wrong_questions.router, prefix="/api/v1/wrong-questions", tags=["错题本"])
app.include_router(progress.router, prefix="/api/v1/progress", tags=["学习进度"])
app.include_router(exams.router, prefix="/api/v1/exams", tags=["试卷"])
app.include_router(ai.router, prefix="/api/v1/ai", tags=["AI助教"])
app.include_router(homework.router, prefix="/api/v1", tags=["作业批改"])
app.include_router(chat.router, prefix="/api/v1", tags=["AI对话助教"])
app.include_router(teacher.router, prefix="/api/v1", tags=["教师端-AI出题助手"])

@app.get("/")
async def root():
    return {
        "message": "数学练习生成器 API",
        "version": "1.0.0",
        "docs": "/docs"
    }

@app.get("/health")
async def health_check():
    return {"status": "ok"}