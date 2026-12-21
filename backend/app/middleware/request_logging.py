import logging
from time import perf_counter

from fastapi import FastAPI, Request
from app.core.config import settings

logger = logging.getLogger(__name__)


def register_request_logging(app: FastAPI) -> None:
    """注册请求日志中间件。"""

    @app.middleware("http")
    async def log_requests(request: Request, call_next):

        start_time = perf_counter()

        method = request.method
        path = request.url.path

        try:
            response = await call_next(request)

        except Exception:
            duration = (perf_counter() - start_time) * 1000

            logger.error(
                "%s %s | 500 | %.2fms",
                method,
                path,
                duration,
            )

            raise

        duration = (perf_counter() - start_time) * 1000

        status_code = response.status_code

        if status_code >= 500:
            level = logging.ERROR

        elif status_code >= 400 or duration > settings.log_slow_request_ms:
            level = logging.WARNING

        else:
            level = logging.INFO

        logger.log(
            level,
            "%s %s | %s | %.2fms",
            method,
            path,
            status_code,
            duration,
        )

        return response