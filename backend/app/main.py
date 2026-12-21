import logging

from fastapi import FastAPI

from app.core.config import settings
from app.core.exception_handlers import register_exception_handlers
from app.core.logging import setup_logging
from app.middleware.request_logging import register_request_logging
from app.modules.system.router import router as system_router


setup_logging()

logger = logging.getLogger(__name__)


app = FastAPI(
    title=settings.app_name,
    description=settings.app_description,
    version=settings.app_version,
    debug=settings.app_debug,
)


app.include_router(system_router)

register_exception_handlers(app)

register_request_logging(app)


logger.info(
    "%s 应用初始化完成，版本=%s，环境=%s",
    settings.app_name,
    settings.app_version,
    settings.app_env,
)