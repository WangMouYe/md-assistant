"""
用户模型
定义用户表结构和字段
"""
from datetime import datetime
from typing import Optional
from sqlmodel import Field, SQLModel


class User(SQLModel, table=True):
    """
    用户表模型

    Attributes:
        id: 用户 ID（主键）
        username: 用户名（唯一）
        password_hash: 密码哈希值
        hf_token: Hugging Face Token（加密存储）
        hf_repo_id: Hugging Face 仓库 ID
        email: 邮箱地址
        avatar_url: 头像 URL
        is_active: 账户是否激活
        last_login_at: 最后登录时间
        created_at: 创建时间
        updated_at: 更新时间
    """

    __tablename__ = "users"

    id: Optional[int] = Field(default=None, primary_key=True)
    username: str = Field(
        max_length=50,
        unique=True,
        index=True,
        description="用户名，3-50字符"
    )
    password_hash: str = Field(
        max_length=255,
        description="bcrypt 加密的密码哈希"
    )
    hf_token: Optional[str] = Field(
        default=None,
        description="Hugging Face Token（AES 加密存储）"
    )
    hf_repo_id: Optional[str] = Field(
        default=None,
        max_length=100,
        description="Hugging Face 仓库 ID"
    )
    email: Optional[str] = Field(
        default=None,
        max_length=100,
        description="邮箱地址"
    )
    avatar_url: Optional[str] = Field(
        default=None,
        max_length=255,
        description="头像 URL"
    )
    is_active: bool = Field(
        default=True,
        description="账户是否激活"
    )
    last_login_at: Optional[datetime] = Field(
        default=None,
        description="最后登录时间"
    )
    created_at: datetime = Field(
        default_factory=datetime.utcnow,
        description="创建时间"
    )
    updated_at: datetime = Field(
        default_factory=datetime.utcnow,
        description="更新时间"
    )
