"""
数据库初始化脚本
"""
import os
from pathlib import Path
from app.core.database import Base, engine
from app.models import User, Practice, Answer, WrongQuestion

def init_db():
    """
    创建所有数据表
    """
    # 确保 data 目录存在
    data_dir = Path("data")
    if not data_dir.exists():
        print("创建 data 目录...")
        data_dir.mkdir(parents=True)

    print("正在创建数据表...")
    Base.metadata.create_all(bind=engine)
    print("数据表创建完成!")
    print(f"数据库文件: {data_dir.absolute()}/mathdb.db")

def drop_db():
    """
    删除所有数据表(谨慎使用)
    """
    print("警告:正在删除所有数据表...")
    Base.metadata.drop_all(bind=engine)
    print("数据表删除完成!")

if __name__ == "__main__":
    init_db()