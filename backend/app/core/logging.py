import logging
from logging.handlers import RotatingFileHandler

from app.core.config import BASE_DIR, settings


LOG_DIR = BASE_DIR / "logs"


def setup_logging() -> None:
    """初始化 ResearchFlow 应用日志系统。"""

    # 1. 创建日志目录
    LOG_DIR.mkdir(parents=True, exist_ok=True)

    # 2. 获取应用日志记录器
    logger = logging.getLogger("app")

    # 3. 防止重复添加处理器
    if logger.handlers:
        return

    # 4. 设置日志等级
    logger.setLevel(settings.log_level)

    # 5. 避免日志继续向根记录器传播
    logger.propagate = False

    # 6. 定义统一日志格式
    formatter = logging.Formatter(
        fmt=(
            "%(asctime)s | "
            "%(levelname)-8s | "
            "%(name)s | "
            "%(message)s"
        ),
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    # 7. 控制台日志处理器
    console_handler = logging.StreamHandler()
    console_handler.setLevel(settings.log_level)
    console_handler.setFormatter(formatter)

    # 8. 普通日志文件处理器
    app_handler = RotatingFileHandler(
        filename=LOG_DIR / "app.log",
        maxBytes=settings.log_file_max_bytes,
        backupCount=settings.log_backup_count,
        encoding="utf-8",
    )
    app_handler.setLevel(settings.log_level)
    app_handler.setFormatter(formatter)

    # 9. 错误日志文件处理器
    error_handler = RotatingFileHandler(
        filename=LOG_DIR / "error.log",
        maxBytes=settings.log_file_max_bytes,
        backupCount=settings.log_backup_count,
        encoding="utf-8",
    )
    error_handler.setLevel(logging.ERROR)
    error_handler.setFormatter(formatter)

    # 10. 注册日志处理器
    logger.addHandler(console_handler)
    logger.addHandler(app_handler)
    logger.addHandler(error_handler)