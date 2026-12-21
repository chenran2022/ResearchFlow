from typing import Generic, TypeVar

from pydantic import BaseModel

from app.core.error_codes import ErrorCode


T = TypeVar("T")


class ApiResponse(BaseModel, Generic[T]):
    """普通 JSON 接口统一响应模型。"""

    code: ErrorCode = ErrorCode.SUCCESS
    message: str = "success"
    data: T