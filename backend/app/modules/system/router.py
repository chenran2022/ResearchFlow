from fastapi import APIRouter, Request


router = APIRouter(
    tags=["系统管理"]
)


@router.get("/health")
async def health_check(request: Request):
    return {
        "status": "ok",
        "service": request.app.title
    }


@router.get("/info")
async def get_info(request: Request):
    return {
        "name": request.app.title,
        "version": request.app.version,
        "description": request.app.description,
        "author": "Shadows"
    }

@router.get("/version")
async def version_check(request: Request):
    return {
        "version": request.app.version
    }