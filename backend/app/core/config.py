"""
配置管理
"""
from pydantic_settings import BaseSettings
from typing import List

class Settings(BaseSettings):
    # 项目配置
    PROJECT_NAME: str = "Math Practice Generator"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"

    # CORS配置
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