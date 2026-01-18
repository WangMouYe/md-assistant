"""
数据库基类和连接管理
使用 SQLModel 进行 ORM 操作
"""
from typing import Generator
from sqlmodel import SQLModel, create_engine, Session
from app.core.config import settings

# 创建数据库引擎
engine = create_engine(
    settings.DATABASE_URL,
    echo=settings.DEBUG,  # 调试模式下打印 SQL 语句
    connect_args={"check_same_thread": False}  # SQLite 需要此参数
)


def create_db_and_tables():
    """
    创建数据库和所有表
    在应用启动时调用
    """
    SQLModel.metadata.create_all(engine)


def get_session() -> Generator[Session, None, None]:
    """
    获取数据库会话
    用作 FastAPI 依赖项

    Yields:
        Session: 数据库会话
    """
    with Session(engine) as session:
        yield session
