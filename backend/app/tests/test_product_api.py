"""产品 API 端点单元测试"""
import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.database import Base, get_db
from app.models.product import Product  # noqa: F401
from app.routers.product import router as product_router


@pytest.fixture
def client():
    """创建测试客户端 - 使用 StaticPool 确保内存数据库共享同一连接"""
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(bind=engine)
    TestSession = sessionmaker(autocommit=False, autoflush=False, bind=engine)

    def override_get_db():
        session = TestSession()
        try:
            yield session
        finally:
            session.close()

    test_app = FastAPI()
    test_app.include_router(product_router)
    test_app.dependency_overrides[get_db] = override_get_db

    with TestClient(test_app) as c:
        yield c


@pytest.fixture
def sample_payload():
    return {
        "name": "测试产品",
        "description": "这是一个测试产品",
        "price": 199.99,
        "stock": 50,
        "category": "测试分类",
    }


def seed_products(client):
    products = [
        {"name": "iPhone 15", "price": 7999.0, "stock": 50, "category": "手机", "description": "苹果手机"},
        {"name": "MacBook Pro", "price": 14999.0, "stock": 20, "category": "电脑", "description": "苹果笔记本"},
        {"name": "AirPods Pro", "price": 1899.0, "stock": 100, "category": "配件", "description": "苹果耳机"},
    ]
    ids = []
    for p in products:
        resp = client.post("/api/products", json=p)
        assert resp.status_code == 201, f"Seed failed: {resp.text}"
        ids.append(resp.json()["id"])
    return ids


# ── POST 创建产品 ─────────────────────────────────

class TestCreateProductAPI:
    def test_create_product_201(self, client, sample_payload):
        """测试成功创建产品返回 201"""
        resp = client.post("/api/products", json=sample_payload)
        assert resp.status_code == 201
        data = resp.json()
        assert data["name"] == "测试产品"
        assert data["price"] == 199.99
        assert data["id"] is not None

    def test_create_product_missing_name(self, client):
        """测试缺少必填字段"""
        resp = client.post("/api/products", json={"price": 100})
        assert resp.status_code == 422

    def test_create_product_invalid_price(self, client):
        """测试价格为负数"""
        resp = client.post("/api/products", json={"name": "坏产品", "price": -10})
        assert resp.status_code == 422

    def test_create_product_zero_price(self, client):
        """测试价格为零"""
        resp = client.post("/api/products", json={"name": "免费?", "price": 0})
        assert resp.status_code == 422


# ── GET 查询产品 ──────────────────────────────────

class TestGetProductsAPI:
    def test_get_products_empty(self, client):
        """测试空数据库返回空列表"""
        resp = client.get("/api/products")
        assert resp.status_code == 200
        data = resp.json()
        assert data["items"] == []
        assert data["total"] == 0

    def test_get_products_with_data(self, client):
        """测试有数据时返回列表"""
        seed_products(client)
        resp = client.get("/api/products")
        data = resp.json()
        assert data["total"] == 3

    def test_get_products_pagination(self, client):
        """测试分页参数"""
        seed_products(client)
        resp = client.get("/api/products?page=1&page_size=2")
        data = resp.json()
        assert len(data["items"]) == 2
        assert data["total"] == 3

    def test_get_products_filter_category(self, client):
        """测试分类筛选"""
        seed_products(client)
        resp = client.get("/api/products?category=手机")
        data = resp.json()
        assert data["total"] == 1

    def test_get_product_by_id(self, client):
        """测试获取单个产品"""
        ids = seed_products(client)
        resp = client.get(f"/api/products/{ids[0]}")
        assert resp.status_code == 200
        assert resp.json()["name"] == "iPhone 15"

    def test_get_product_not_found(self, client):
        """测试获取不存在的产品返回 404"""
        resp = client.get("/api/products/999")
        assert resp.status_code == 404


# ── PUT 更新产品 ──────────────────────────────────

class TestUpdateProductAPI:
    def test_update_product_success(self, client):
        """测试成功更新产品"""
        ids = seed_products(client)
        resp = client.put(f"/api/products/{ids[0]}", json={"name": "iPhone 16"})
        assert resp.status_code == 200
        assert resp.json()["name"] == "iPhone 16"

    def test_update_product_partial(self, client):
        """测试部分更新"""
        ids = seed_products(client)
        resp = client.put(f"/api/products/{ids[0]}", json={"price": 8999.0})
        data = resp.json()
        assert data["price"] == 8999.0
        assert data["name"] == "iPhone 15"

    def test_update_product_not_found(self, client):
        """测试更新不存在的产品"""
        resp = client.put("/api/products/999", json={"name": "不存在"})
        assert resp.status_code == 404


# ── DELETE 删除产品 ────────────────────────────────

class TestDeleteProductAPI:
    def test_delete_product_success(self, client):
        """测试成功删除产品"""
        ids = seed_products(client)
        resp = client.delete(f"/api/products/{ids[0]}")
        assert resp.status_code == 200
        resp = client.get(f"/api/products/{ids[0]}")
        assert resp.status_code == 404

    def test_delete_product_not_found(self, client):
        """测试删除不存在的产品"""
        resp = client.delete("/api/products/999")
        assert resp.status_code == 404


# ── GET 搜索产品 ──────────────────────────────────

class TestSearchProductsAPI:
    def test_search_products(self, client):
        """测试搜索功能"""
        seed_products(client)
        resp = client.get("/api/products/search?keyword=苹果")
        assert resp.status_code == 200
        assert len(resp.json()) == 3

    def test_search_no_results(self, client):
        """测试无匹配结果"""
        seed_products(client)
        resp = client.get("/api/products/search?keyword=不存在xyz")
        assert resp.json() == []

    def test_search_missing_keyword(self, client):
        """测试缺少关键词参数"""
        resp = client.get("/api/products/search")
        assert resp.status_code == 422


# ── GET 分类列表 ──────────────────────────────────

class TestCategoriesAPI:
    def test_get_categories(self, client):
        """测试获取分类列表"""
        seed_products(client)
        resp = client.get("/api/products/categories")
        assert set(resp.json()) == {"手机", "电脑", "配件"}

    def test_get_categories_empty(self, client):
        """测试空数据库分类"""
        resp = client.get("/api/products/categories")
        assert resp.json() == []
