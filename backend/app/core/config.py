from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Literal

from pydantic import Field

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

    # 日志配置
    log_level: Literal[
        "DEBUG",
        "INFO",
        "WARNING",
        "ERROR",
        "CRITICAL",
    ] = "INFO"

    log_file_max_bytes: int = Field(
        default=10 * 1024 * 1024,
        gt=0,
    )

    log_backup_count: int = Field(
        default=5,
        ge=1,
    )

    log_slow_request_ms: int = Field(
        default=1000,
        ge=0,
    )

settings = Settings()