"""
配置管理

配置优先级（从高到低）：
1. 环境变量（Environment Variables）
2. .env 文件
3. 代码中的默认值

使用示例：
- 本地开发：修改 .env 文件
- Docker部署：在 docker-compose.yml 中设置环境变量
- 生产环境：使用系统环境变量
"""
from pydantic_settings import BaseSettings
from typing import List

class Settings(BaseSettings):
    # 项目配置
    PROJECT_NAME: str = "Math Practice Generator"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"

    # CORS配置
    # 允许访问后端API的前端地址，多个地址用逗号分隔
    # 默认值包含常用的本地开发端口，生产环境请通过环境变量覆盖
    ALLOWED_ORIGINS: str = "http://localhost:5173,http://localhost:3000,http://localhost:3001,http://127.0.0.1:5173,http://127.0.0.1:3000,http://127.0.0.1:3001"

    @property
    def cors_origins(self) -> List[str]:
        """解析CORS origins为列表"""
        return [origin.strip() for origin in self.ALLOWED_ORIGINS.split(",")]

    # 数据库配置 (SQLite)
    DATABASE_URL: str = "sqlite:///./data/mathdb.db"

    # JWT配置
    SECRET_KEY: str = "your-secret-key-change-this-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    # Redis配置
    REDIS_URL: str = "redis://localhost:6379/0"

    # OpenAI配置
    OPENAI_API_KEY: str = ""
    OPENAI_BASE_URL: str = "https://api.openai.com/v1"
    OPENAI_MODEL: str = "gpt-4o-mini"
    OPENAI_TIMEOUT: int = 30

    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()