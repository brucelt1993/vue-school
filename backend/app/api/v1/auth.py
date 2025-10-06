"""
认证相关API
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.user import UserRegister, UserLogin, TokenResponse, UserResponse
from app.services.auth_service import AuthService
from app.core.dependencies import get_current_user
from app.models.user import User

router = APIRouter()


@router.post("/register", response_model=dict, status_code=status.HTTP_201_CREATED)
async def register(
    user_data: UserRegister,
    db: Session = Depends(get_db)
):
    """
    用户注册

    - **username**: 用户名 (3-50字符)
    - **email**: 邮箱
    - **password**: 密码 (6-50字符)
    - **nickname**: 昵称 (可选)
    """
    try:
        user = AuthService.register(db, user_data)
        return {
            "code": 200,
            "message": "注册成功",
            "data": {
                "user": UserResponse.model_validate(user)
            }
        }
    except HTTPException as e:
        return {
            "code": e.status_code,
            "message": e.detail,
            "data": None
        }


@router.post("/login", response_model=dict)
async def login(
    login_data: UserLogin,
    db: Session = Depends(get_db)
):
    """
    用户登录

    - **username**: 用户名或邮箱
    - **password**: 密码

    返回: JWT Token 和用户信息
    """
    try:
        user, access_token = AuthService.login(db, login_data)
        return {
            "code": 200,
            "message": "登录成功",
            "data": {
                "access_token": access_token,
                "token_type": "bearer",
                "user": UserResponse.model_validate(user)
            }
        }
    except HTTPException as e:
        return {
            "code": e.status_code,
            "message": e.detail,
            "data": None
        }


@router.get("/me", response_model=dict)
async def get_current_user_info(
    current_user: User = Depends(get_current_user)
):
    """
    获取当前登录用户信息

    需要认证: 是
    """
    return {
        "code": 200,
        "message": "success",
        "data": {
            "user": UserResponse.model_validate(current_user)
        }
    }


@router.post("/logout", response_model=dict)
async def logout(current_user: User = Depends(get_current_user)):
    """
    用户登出

    需要认证: 是

    注意: JWT 是无状态的，实际的登出由前端删除 Token 实现
    """
    return {
        "code": 200,
        "message": "登出成功",
        "data": None
    }