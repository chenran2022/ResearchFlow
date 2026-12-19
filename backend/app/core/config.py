from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


BASE_DIR = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    """ResearchFlow 后端应用配置。"""

    app_name: str = "ResearchFlow"
    app_version: str = "0.1.0"
    app_description: str = "AI 智能科研助手后端服务"
    app_debug: bool = False
    app_env: str = "development"

    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )


settings = Settings()