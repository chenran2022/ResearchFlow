import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.core.exception_handlers import register_exception_handlers
from app.core.exceptions import (
    KnowledgeBaseNotFoundError,
    PaperNotFoundError,
)
from app.main import app


@pytest.fixture
def client():
    """正式应用的测试客户端。"""

    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture
def exception_client():
    """专门测试异常处理器的客户端。"""

    test_app = FastAPI(debug=False)

    register_exception_handlers(test_app)

    @test_app.get("/papers/{paper_id}")
    async def get_paper(paper_id: int):
        raise PaperNotFoundError(paper_id)

    @test_app.get("/knowledge-bases/{knowledge_base_id}")
    async def get_knowledge_base(knowledge_base_id: int):
        raise KnowledgeBaseNotFoundError(knowledge_base_id)

    @test_app.get("/error")
    async def trigger_error():
        raise RuntimeError("测试内部异常")

    with TestClient(
        test_app,
        raise_server_exceptions=False,
    ) as test_client:
        yield test_client