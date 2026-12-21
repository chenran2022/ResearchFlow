from fastapi.testclient import TestClient

from app.main import app
import pytest

def test_health(client: TestClient):
    """测试健康检查接口。"""

    response = client.get("/health")

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "ok"
    assert data["service"] == app.title


def test_app_info(client: TestClient):
    """测试应用信息接口。"""

    response = client.get("/info")

    assert response.status_code == 200

    result = response.json()

    assert result["code"] == 0
    assert result["message"] == "success"

    data = result["data"]

    assert data["name"] == app.title
    assert data["version"] == app.version
    assert data["description"] == app.description
    assert data["author"] == "Shadows"


def test_version(client: TestClient):
    """测试版本查询接口。"""

    response = client.get("/version")

    assert response.status_code == 200

    result = response.json()

    assert result["code"] == 0
    assert result["message"] == "success"
    assert result["data"]["version"] == app.version


def test_route_not_found(client: TestClient):
    """测试不存在的路由。"""

    response = client.get("/abcdef")

    assert response.status_code == 404

    result = response.json()

    assert result["code"] == 101
    assert result["message"] == "请求的接口不存在"
    assert result["data"] is None


@pytest.mark.parametrize(
    "method",
    ["POST", "PUT", "DELETE"],
)
def test_method_not_allowed(
    client: TestClient,
    method: str,
):
    """测试健康检查接口不允许的请求方法。"""

    response = client.request(method, "/health")

    assert response.status_code == 405

    result = response.json()

    assert result["code"] == 102
    assert result["message"] == "请求方法不允许"
    assert result["data"] is None


@pytest.mark.parametrize(
    "url",
    [
        "/debug/slow",
        "/debug/error",
        "/debug/papers/123",
        "/debug/knowledge-bases/123",
    ],
)
def test_debug_routes_removed(
    client: TestClient,
    url: str,
):
    """确保正式应用不包含临时调试接口。"""

    response = client.get(url)

    assert response.status_code == 404

    result = response.json()

    assert result["code"] == 101
    assert result["message"] == "请求的接口不存在"