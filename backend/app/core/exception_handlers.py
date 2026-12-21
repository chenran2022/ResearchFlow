import logging

from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.core.error_codes import ErrorCode
from app.core.exceptions import AppException
from app.core.response import ApiResponse


logger = logging.getLogger(__name__)

def error_response(
    code: ErrorCode,
    message: str,
    status_code: int,
    headers: dict[str, str] | None = None,
) -> JSONResponse:
    """构造统一错误响应。"""

    response = ApiResponse[None](
        code=code,
        message=message,
        data=None,
    )

    return JSONResponse(
        status_code=status_code,
        content=response.model_dump(mode="json"),
        headers=headers,
    )


def register_exception_handlers(app: FastAPI) -> None:

    @app.exception_handler(AppException)
    async def handle_app_exception(
        request: Request,
        exc: AppException,
    ) -> JSONResponse:
        return error_response(
            code=exc.code,
            message=exc.message,
            status_code=exc.status_code,
        )
    

    @app.exception_handler(RequestValidationError)
    async def handle_validation_exception(
        request: Request,
        exc: RequestValidationError,
    ) -> JSONResponse:
        errors = exc.errors()

        messages = []

        for error in errors:
            field = ".".join(
                str(item) for item in error["loc"]
            )

            messages.append(
                f"{field}: {error['msg']}"
            )

        return error_response(
            code=ErrorCode.INVALID_PARAMS,
            message="请求参数错误：" + "；".join(messages),
            status_code=422,
        )

    
    @app.exception_handler(StarletteHTTPException)
    async def handle_http_exception(
        request: Request,
        exc: StarletteHTTPException,
    ) -> JSONResponse:
        if exc.status_code == status.HTTP_404_NOT_FOUND:
            code = ErrorCode.ROUTE_NOT_FOUND
            message = "请求的接口不存在"

        elif exc.status_code == status.HTTP_405_METHOD_NOT_ALLOWED:
            code = ErrorCode.METHOD_NOT_ALLOWED
            message = "请求方法不允许"

        else:
            code = ErrorCode.HTTP_ERROR
            message = "HTTP请求处理失败"

        return error_response(
            code=code,
            message=message,
            status_code=exc.status_code,
            headers=exc.headers,
        )


    @app.exception_handler(Exception)
    async def handle_unexpected_exception(
        request: Request,
        exc: Exception,
    ) -> JSONResponse:
        logger.exception(
            "Unhandled exception on %s %s",
            request.method,
            request.url.path,
        )

        return error_response(
            code=ErrorCode.INTERNAL_ERROR,
            message="服务器内部错误",
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )