from fastapi import FastAPI

app=FastAPI(
    title="ResearchFlow",
    description="AI 智能科研助手后端服务",
    version="0.1.0"
)

@app.get("/health")
async def health_check():
    return {
        "status": "ok",
        "service": "ResearchFlow"
    }


@app.get("/info")
async def get_info():
    return {
        "name": app.title,
        "version": "0.1.0",
        "description":app.description,
        "author": "你的名字"
    }