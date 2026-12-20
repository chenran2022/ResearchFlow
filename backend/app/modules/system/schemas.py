from pydantic import BaseModel


class HealthResponse(BaseModel):
    """健康检查接口响应模型。"""

    status: str
    service: str


class AppInfoResponse(BaseModel):
    """应用基本信息响应模型。"""

    name: str
    version: str
    description: str
    env: str
    author: str


class VersionResponse(BaseModel):
    version: str