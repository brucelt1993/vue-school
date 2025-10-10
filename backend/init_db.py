"""
数据库初始化脚本
创建所有数据表
"""
import sys
from pathlib import Path

# 添加项目根目录到 Python 路径
backend_dir = Path(__file__).parent
sys.path.insert(0, str(backend_dir))

from app.core.database import engine, Base
from app.models import User, Practice, Answer, WrongQuestion, Exam, LearningReport, Homework, HomeworkQuestion, ChatConversation, ChatMessage

def init_database():
    """初始化数据库，创建所有表"""
    print("开始初始化数据库...")

    # 创建所有表
    Base.metadata.create_all(bind=engine)

    print("数据库初始化完成！")
    print(f"数据库文件位置: {backend_dir / 'data' / 'mathdb.db'}")
    print("\n已创建的表:")
    for table_name in Base.metadata.tables.keys():
        print(f"  - {table_name}")

if __name__ == "__main__":
    init_database()
