"""
应用配置管理
使用 pydantic-settings 管理环境变量
"""
from typing import List
from pydantic_settings import BaseSettings
from pydantic import Field, field_validator


class Settings(BaseSettings):
    """应用配置类"""

    # 应用配置
    APP_NAME: str = Field(default="md-assistant", description="应用名称")
    APP_VERSION: str = Field(default="1.0.0", description="应用版本")
    DEBUG: bool = Field(default=True, description="调试模式")

    # 服务器配置
    HOST: str = Field(default="0.0.0.0", description="服务器地址")
    PORT: int = Field(default=8000, description="服务器端口")

    # 数据库配置
    DATABASE_URL: str = Field(
        default="sqlite:///./storage/db/md_assistant.db",
        description="数据库连接 URL"
    )

    # JWT 配置
    SECRET_KEY: str = Field(
        default="your-secret-key-here-change-in-production",
        description="JWT 密钥"
    )
    ALGORITHM: str = Field(default="HS256", description="JWT 算法")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(
        default=43200,  # 30 天
        description="访问令牌过期时间（分钟）"
    )

    # 文件上传配置
    UPLOAD_DIR: str = Field(default="./storage/uploads", description="上传目录")
    MAX_UPLOAD_SIZE: int = Field(
        default=5242880,  # 5MB
        description="最大上传文件大小（字节）"
    )

    # CORS 配置
    CORS_ORIGINS: List[str] = Field(
        default=["http://localhost:3000", "http://localhost:5173"],
        description="允许的跨域来源"
    )

    @field_validator("CORS_ORIGINS", mode="before")
    @classmethod
    def parse_cors_origins(cls, v):
        """解析 CORS_ORIGINS，支持逗号分隔的字符串"""
        if isinstance(v, str):
            return [origin.strip() for origin in v.split(",")]
        return v

    # Hugging Face 配置
    HF_TOKEN: str = Field(default="", description="Hugging Face Token")
    HF_REPO_ID: str = Field(default="", description="Hugging Face 仓库 ID")

    # 加密密钥
    ENCRYPTION_KEY: str = Field(
        default="your-encryption-key-here-change-in-production",
        description="用于加密敏感数据的密钥"
    )

    model_config = {
        "env_file": ".env",
        "env_file_encoding": "utf-8",
        "case_sensitive": True,
    }


# 创建全局配置实例
settings = Settings()
