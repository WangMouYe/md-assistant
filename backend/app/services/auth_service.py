"""
认证服务
处理用户注册、登录、Token 验证等业务逻辑
"""
from datetime import datetime
from typing import Optional
from sqlmodel import Session, select
from fastapi import HTTPException, status

from app.models.user import User
from app.core.security import verify_password, get_password_hash, create_access_token
from app.schemas.user import UserRegister, UserLogin


class AuthService:
    """认证服务类"""

    @staticmethod
    def register(session: Session, user_data: UserRegister) -> User:
        """
        用户注册

        Args:
            session: 数据库会话
            user_data: 用户注册数据

        Returns:
            User: 创建的用户对象

        Raises:
            HTTPException: 用户名已存在时抛出 409 错误
        """
        # 检查用户名是否已存在
        statement = select(User).where(User.username == user_data.username)
        existing_user = session.exec(statement).first()

        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="用户名已存在"
            )

        # 创建新用户
        user = User(
            username=user_data.username,
            password_hash=get_password_hash(user_data.password),
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow()
        )

        session.add(user)
        session.commit()
        session.refresh(user)

        return user

    @staticmethod
    def login(session: Session, login_data: UserLogin) -> tuple[User, str]:
        """
        用户登录

        Args:
            session: 数据库会话
            login_data: 用户登录数据

        Returns:
            tuple[User, str]: 用户对象和访问令牌

        Raises:
            HTTPException: 用户名或密码错误时抛出 401 错误
        """
        # 查找用户
        statement = select(User).where(User.username == login_data.username)
        user = session.exec(statement).first()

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

        # 检查账户是否激活
        if not user.is_active:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="账户已被禁用"
            )

        # 更新最后登录时间
        user.last_login_at = datetime.utcnow()
        session.add(user)
        session.commit()
        session.refresh(user)

        # 生成访问令牌
        access_token = create_access_token(
            data={"sub": str(user.id), "username": user.username}
        )

        return user, access_token

    @staticmethod
    def get_user_by_id(session: Session, user_id: int) -> Optional[User]:
        """
        根据用户 ID 获取用户

        Args:
            session: 数据库会话
            user_id: 用户 ID

        Returns:
            Optional[User]: 用户对象，不存在则返回 None
        """
        statement = select(User).where(User.id == user_id)
        return session.exec(statement).first()

    @staticmethod
    def get_user_by_username(session: Session, username: str) -> Optional[User]:
        """
        根据用户名获取用户

        Args:
            session: 数据库会话
            username: 用户名

        Returns:
            Optional[User]: 用户对象，不存在则返回 None
        """
        statement = select(User).where(User.username == username)
        return session.exec(statement).first()
