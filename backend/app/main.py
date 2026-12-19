from fastapi import FastAPI

from app.modules.system.router import router as system_router


app = FastAPI(
    title="ResearchFlow",
    description="AI 智能科研助手后端服务",
    version="0.1.0"
)


app.include_router(system_router)