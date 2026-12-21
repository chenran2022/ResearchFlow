from typing import Generic, TypeVar

from pydantic import BaseModel


T = TypeVar("T")


class ApiResponse(BaseModel, Generic[T]):
    """统一的 API 成功响应模型。"""

    code: int = 0
    message: str = "success"
    data: T | None = None