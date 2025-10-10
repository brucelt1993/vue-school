"""
认证服务
"""
from typing import Optional
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.user import User
from app.schemas.user import UserRegister, UserLogin
from app.repositories.user_repo import UserRepository
from app.core.security import verify_password, create_access_token


class AuthService:
    """认证服务类"""

    @staticmethod
    def register(db: Session, user_data: UserRegister) -> User:
        """
        用户注册

        Args:
            db: 数据库会话
            user_data: 注册数据

        Returns:
            创建的用户

        Raises:
            HTTPException: 用户名或邮箱已存在
        """
        # 检查用户名是否已存在
        existing_user = UserRepository.get_by_username(db, user_data.username)
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="用户名已存在"
            )

        # 检查邮箱是否已存在
        existing_email = UserRepository.get_by_email(db, user_data.email)
        if existing_email:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="邮箱已被注册"
            )

        # 创建用户
        user = UserRepository.create(
            db,
            username=user_data.username,
            email=user_data.email,
            password=user_data.password,
            nickname=user_data.nickname,
            role=user_data.role
        )

        return user

    @staticmethod
    def login(db: Session, login_data: UserLogin) -> tuple[User, str]:
        """
        用户登录

        Args:
            db: 数据库会话
            login_data: 登录数据

        Returns:
            (用户对象, JWT Token)

        Raises:
            HTTPException: 用户名或密码错误
        """
        # 查找用户（支持用户名或邮箱登录）
        user = UserRepository.get_by_username_or_email(db, login_data.username)

        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="用户名或密码错误"
            )

        # 验证密码
        if not verify_password(login_data.password, user.password_hash):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="用户名或密码错误"
            )

        # 检查用户是否激活
        if not user.is_active:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="账号已被禁用"
            )

        # 生成 JWT Token
        access_token = create_access_token(
            data={"sub": str(user.id), "username": user.username, "role": user.role.value}
        )

        return user, access_token

    @staticmethod
    def get_current_user(db: Session, user_id: int) -> Optional[User]:
        """
        获取当前登录用户

        Args:
            db: 数据库会话
            user_id: 用户ID

        Returns:
            用户对象
        """
        return UserRepository.get_by_id(db, user_id)
