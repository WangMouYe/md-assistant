"""
用户相关的 Schema 定义
用于 API 请求和响应的数据验证
"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, field_validator


class UserRegister(BaseModel):
    """用户注册请求 Schema"""

    username: str = Field(
        ...,
        min_length=3,
        max_length=50,
        description="用户名，3-50字符"
    )
    password: str = Field(
        ...,
        min_length=6,
        max_length=50,
        description="密码，6-50字符"
    )

    @field_validator("username")
    @classmethod
    def validate_username(cls, v: str) -> str:
        """验证用户名格式"""
        if not v.replace("_", "").replace("-", "").isalnum():
            raise ValueError("用户名只能包含字母、数字、下划线和连字符")
        return v


class UserLogin(BaseModel):
    """用户登录请求 Schema"""

    username: str = Field(..., description="用户名")
    password: str = Field(..., description="密码")


class UserResponse(BaseModel):
    """用户响应 Schema（不包含密码）"""

    id: int
    username: str
    email: Optional[str] = None
    avatar_url: Optional[str] = None
    is_active: bool
    created_at: datetime
    last_login_at: Optional[datetime] = None

    model_config = {"from_attributes": True}


class TokenResponse(BaseModel):
    """Token 响应 Schema"""

    access_token: str = Field(..., description="访问令牌")
    token_type: str = Field(default="bearer", description="令牌类型")
    expires_in: int = Field(..., description="过期时间（秒）")
    user: UserResponse = Field(..., description="用户信息")
