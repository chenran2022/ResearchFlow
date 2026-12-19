from fastapi import FastAPI

from app.core.config import settings
from app.modules.system.router import router as system_router


app = FastAPI(
    title=settings.app_name,
    description=settings.app_description,
    version=settings.app_version,
    debug=settings.app_debug,
)


app.include_router(system_router)