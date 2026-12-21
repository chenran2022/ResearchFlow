import pytest
from fastapi.testclient import TestClient


@pytest.mark.parametrize(
    "url, expected_code, expected_message",
    [
        ("/papers/123", 1001, "论文 123 不存在"),
        ("/knowledge-bases/123", 2001, "知识库 123 不存在"),
    ],
)
def test_business_exception(
    exception_client: TestClient,
    url: str,
    expected_code: int,
    expected_message: str,
):
    """测试自定义业务异常。"""

    response = exception_client.get(url)

    assert response.status_code == 404

    result = response.json()

    assert result["code"] == expected_code
    assert result["message"] == expected_message
    assert result["data"] is None

def test_validation_error(exception_client: TestClient):
    """测试请求参数类型错误。"""

    response = exception_client.get("/papers/abc")

    assert response.status_code == 422

    result = response.json()

    assert result["code"] == 100
    assert "请求参数错误" in result["message"]
    assert "paper_id" in result["message"]
    assert result["data"] is None

def test_internal_server_error(exception_client: TestClient):
    """测试服务器内部异常。"""

    response = exception_client.get("/error")

    assert response.status_code == 500

    result = response.json()

    assert result["code"] == 9000
    assert result["message"] == "服务器内部错误"
    assert result["data"] is None