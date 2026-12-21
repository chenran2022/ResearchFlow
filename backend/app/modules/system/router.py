from fastapi import APIRouter, Request
from app.core.config import settings

from app.modules.system.schemas import (
    AppInfoResponse,
    HealthResponse,
    VersionResponse,
)
from app.core.response import ApiResponse

router = APIRouter(
    tags=["系统管理"]
)


@router.get("/health", response_model=HealthResponse)
async def health_check(request: Request):
    return {
        "status": "ok",
        "service": request.app.title
    }


@router.get("/info", response_model=ApiResponse[AppInfoResponse])
async def get_info(request: Request):

    info = AppInfoResponse(
        name=request.app.title,
        version=request.app.version,
        description=request.app.description,
        env=settings.app_env,
        author="Shadows",
    )

    return ApiResponse[AppInfoResponse](data=info)



@router.get("/version", response_model=ApiResponse[VersionResponse])
async def version_check(request: Request):
    info =VersionResponse(
        version=request.app.version,
    )
    return ApiResponse[VersionResponse](data=info)