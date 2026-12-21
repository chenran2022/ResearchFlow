from fastapi import APIRouter, Request
from app.core.config import settings

from app.modules.system.schemas import (
    AppInfoResponse,
    HealthResponse,
    VersionResponse,
)
from app.core.response import ApiResponse
import asyncio

router = APIRouter(
    tags=["系统管理"]
)

@router.get("/debug/slow")
async def debug_slow_request():
    await asyncio.sleep(2)

    return {"message": "慢请求测试完成"}

    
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


from app.core.exceptions import PaperNotFoundError,KnowledgeBaseNotFoundError

@router.get("/debug/papers/{paper_id}")
async def debug_paper_not_found(paper_id: int):
    raise PaperNotFoundError(paper_id)

@router.get("/debug/error")
async def debug_unexpected_error():
    raise RuntimeError("内部测试错误")

@router.get("/debug/knowledge-bases/{knowledge_base_id}")
async def debug_knowledgebases_not_found(knowledge_base_id: int):
    raise KnowledgeBaseNotFoundError(knowledge_base_id)