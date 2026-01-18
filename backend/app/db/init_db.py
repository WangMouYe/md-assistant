"""
数据库初始化脚本
用于创建数据库表和初始数据
"""
import os
from pathlib import Path
from sqlmodel import Session

from app.db.base import engine, create_db_and_tables
from app.models.user import User
from app.core.security import get_password_hash


def init_database():
    """
    初始化数据库
    创建所有表和初始数据
    """
    print("[INFO] 开始初始化数据库...")

    # 确保数据库目录存在
    db_path = Path("./storage/db")
    db_path.mkdir(parents=True, exist_ok=True)
    print(f"[INFO] 数据库目录: {db_path.absolute()}")

    # 创建所有表
    create_db_and_tables()
    print("[INFO] 数据库表创建完成")

    print("[INFO] 数据库初始化完成！")


def create_default_user():
    """
    创建默认管理员用户（可选）
    用户名: admin
    密码: admin123
    """
    with Session(engine) as session:
        # 检查是否已存在管理员用户
        from sqlmodel import select
        statement = select(User).where(User.username == "admin")
        existing_user = session.exec(statement).first()

        if existing_user:
            print("[INFO] 管理员用户已存在，跳过创建")
            return

        # 创建管理员用户
        admin_user = User(
            username="admin",
            password_hash=get_password_hash("admin123"),
            is_active=True
        )

        session.add(admin_user)
        session.commit()
        print("[INFO] 默认管理员用户创建成功")
        print("[INFO] 用户名: admin")
        print("[INFO] 密码: admin123")
        print("[WARN] 请在生产环境中修改默认密码！")


if __name__ == "__main__":
    init_database()
    # 如果需要创建默认用户，取消下面的注释
    # create_default_user()
