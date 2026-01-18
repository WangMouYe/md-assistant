"""
认证相关 API 路由
提供用户注册、登录、获取当前用户信息等接口
"""
from typing import Annotated
from fastapi import APIRouter, Depends, status
from sqlmodel import Session

from app.db.base import get_session
from app.schemas.user import UserRegister, UserLogin, TokenResponse, UserResponse
from app.schemas.common import ResponseModel
from app.services.auth_service import AuthService
from app.api.deps import CurrentUser
from app.core.config import settings

router = APIRouter(prefix="/auth", tags=["认证"])


@router.post(
    "/register",
    response_model=ResponseModel[UserResponse],
    status_code=status.HTTP_201_CREATED,
    summary="用户注册",
    description="创建新用户账户"
)
def register(
    user_data: UserRegister,
    session: Annotated[Session, Depends(get_session)]
):
    """
    用户注册接口

    Args:
        user_data: 用户注册数据
        session: 数据库会话

    Returns:
        ResponseModel[UserResponse]: 包含用户信息的响应
    """
    user = AuthService.register(session, user_data)
    return ResponseModel(
        code=201,
        message="注册成功",
        data=UserResponse.model_validate(user)
    )


@router.post(
    "/login",
    response_model=ResponseModel[TokenResponse],
    summary="用户登录",
    description="用户登录并获取访问令牌"
)
def login(
    login_data: UserLogin,
    session: Annotated[Session, Depends(get_session)]
):
    """
    用户登录接口

    Args:
        login_data: 用户登录数据
        session: 数据库会话

    Returns:
        ResponseModel[TokenResponse]: 包含访问令牌和用户信息的响应
    """
    user, access_token = AuthService.login(session, login_data)

    # 计算过期时间（秒）
    expires_in = settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60

    token_response = TokenResponse(
        access_token=access_token,
        token_type="bearer",
        expires_in=expires_in,
        user=UserResponse.model_validate(user)
    )

    return ResponseModel(
        code=200,
        message="登录成功",
        data=token_response
    )


@router.get(
    "/me",
    response_model=ResponseModel[UserResponse],
    summary="获取当前用户信息",
    description="获取当前登录用户的详细信息"
)
def get_current_user_info(current_user: CurrentUser):
    """
    获取当前用户信息接口

    Args:
        current_user: 当前登录用户（通过依赖注入）

    Returns:
        ResponseModel[UserResponse]: 包含用户信息的响应
    """
    return ResponseModel(
        code=200,
        message="获取成功",
        data=UserResponse.model_validate(current_user)
    )
