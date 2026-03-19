"""产品服务层单元测试"""
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.database import Base
from app.models.product import Product
from app.schemas.product import ProductCreate, ProductUpdate
from app.services.product import ProductService


# ── 测试数据库 fixture ──────────────────────────────

@pytest.fixture
def db_session():
    """为每个测试创建独立的内存数据库"""
    engine = create_engine("sqlite:///:memory:", connect_args={"check_same_thread": False})
    Base.metadata.create_all(bind=engine)
    TestSession = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = TestSession()
    yield session
    session.close()


@pytest.fixture
def sample_product_data():
    """示例产品数据"""
    return ProductCreate(
        name="无线蓝牙耳机",
        description="高品质主动降噪蓝牙耳机",
        price=299.00,
        stock=150,
        category="电子产品",
        image_url="https://example.com/headphones.jpg",
        is_active=True,
    )


@pytest.fixture
def seeded_db(db_session):
    """预填充数据的数据库"""
    products = [
        Product(name="iPhone 15", description="苹果手机", price=7999.0, stock=50, category="手机"),
        Product(name="MacBook Pro", description="苹果笔记本", price=14999.0, stock=20, category="电脑"),
        Product(name="AirPods Pro", description="苹果耳机", price=1899.0, stock=100, category="配件"),
        Product(name="Samsung S24", description="三星手机", price=6999.0, stock=80, category="手机", is_active=False),
    ]
    db_session.add_all(products)
    db_session.commit()
    return db_session


# ── 创建产品测试 ──────────────────────────────────

class TestCreateProduct:

    def test_create_product_success(self, db_session, sample_product_data):
        """测试成功创建产品"""
        product = ProductService.create_product(db_session, sample_product_data)

        assert product.id is not None
        assert product.name == "无线蓝牙耳机"
        assert product.price == 299.00
        assert product.stock == 150
        assert product.category == "电子产品"
        assert product.is_active is True

    def test_create_product_default_values(self, db_session):
        """测试创建产品时的默认值"""
        data = ProductCreate(name="简单产品", price=99.0)
        product = ProductService.create_product(db_session, data)

        assert product.stock == 0
        assert product.category == "未分类"
        assert product.description == ""
        assert product.is_active is True

    def test_create_multiple_products(self, db_session):
        """测试创建多个产品"""
        for i in range(5):
            data = ProductCreate(name=f"产品{i}", price=10.0 * (i + 1))
            ProductService.create_product(db_session, data)

        items, total = ProductService.get_products(db_session)
        assert total == 5


# ── 查询产品测试 ──────────────────────────────────

class TestGetProducts:

    def test_get_products_with_pagination(self, seeded_db):
        """测试分页查询"""
        items, total = ProductService.get_products(seeded_db, page=1, page_size=2)
        assert total == 4
        assert len(items) == 2

    def test_get_products_second_page(self, seeded_db):
        """测试获取第二页"""
        items, total = ProductService.get_products(seeded_db, page=2, page_size=2)
        assert total == 4
        assert len(items) == 2

    def test_get_products_filter_by_category(self, seeded_db):
        """测试按分类筛选"""
        items, total = ProductService.get_products(seeded_db, category="手机")
        assert total == 2
        assert all(p.category == "手机" for p in items)

    def test_get_products_filter_by_active(self, seeded_db):
        """测试按上架状态筛选"""
        items, total = ProductService.get_products(seeded_db, is_active=True)
        assert total == 3
        assert all(p.is_active is True for p in items)

    def test_get_product_by_id(self, seeded_db):
        """测试根据 ID 查询"""
        product = ProductService.get_product_by_id(seeded_db, 1)
        assert product is not None
        assert product.name == "iPhone 15"

    def test_get_product_by_id_not_found(self, seeded_db):
        """测试查询不存在的产品"""
        product = ProductService.get_product_by_id(seeded_db, 999)
        assert product is None

    def test_get_empty_page(self, seeded_db):
        """测试空页码"""
        items, total = ProductService.get_products(seeded_db, page=100, page_size=10)
        assert total == 4
        assert len(items) == 0


# ── 更新产品测试 ──────────────────────────────────

class TestUpdateProduct:

    def test_update_product_name(self, seeded_db):
        """测试更新产品名称"""
        update_data = ProductUpdate(name="iPhone 15 Pro Max")
        product = ProductService.update_product(seeded_db, 1, update_data)

        assert product is not None
        assert product.name == "iPhone 15 Pro Max"
        assert product.price == 7999.0  # 其他字段不变

    def test_update_product_price_and_stock(self, seeded_db):
        """测试同时更新价格和库存"""
        update_data = ProductUpdate(price=6999.0, stock=30)
        product = ProductService.update_product(seeded_db, 1, update_data)

        assert product.price == 6999.0
        assert product.stock == 30

    def test_update_product_deactivate(self, seeded_db):
        """测试下架产品"""
        update_data = ProductUpdate(is_active=False)
        product = ProductService.update_product(seeded_db, 1, update_data)
        assert product.is_active is False

    def test_update_nonexistent_product(self, seeded_db):
        """测试更新不存在的产品"""
        update_data = ProductUpdate(name="不存在")
        product = ProductService.update_product(seeded_db, 999, update_data)
        assert product is None


# ── 删除产品测试 ──────────────────────────────────

class TestDeleteProduct:

    def test_delete_product_success(self, seeded_db):
        """测试成功删除产品"""
        result = ProductService.delete_product(seeded_db, 1)
        assert result is True

        product = ProductService.get_product_by_id(seeded_db, 1)
        assert product is None

    def test_delete_nonexistent_product(self, seeded_db):
        """测试删除不存在的产品"""
        result = ProductService.delete_product(seeded_db, 999)
        assert result is False

    def test_delete_then_count(self, seeded_db):
        """测试删除后总数减少"""
        _, total_before = ProductService.get_products(seeded_db)
        ProductService.delete_product(seeded_db, 1)
        _, total_after = ProductService.get_products(seeded_db)
        assert total_after == total_before - 1


# ── 搜索产品测试 ──────────────────────────────────

class TestSearchProducts:

    def test_search_by_name(self, seeded_db):
        """测试按名称搜索"""
        results = ProductService.search_products(seeded_db, "iPhone")
        assert len(results) == 1
        assert results[0].name == "iPhone 15"

    def test_search_by_description(self, seeded_db):
        """测试按描述搜索"""
        results = ProductService.search_products(seeded_db, "苹果")
        assert len(results) == 3  # iPhone, MacBook, AirPods

    def test_search_no_results(self, seeded_db):
        """测试无匹配结果"""
        results = ProductService.search_products(seeded_db, "不存在的产品xyz")
        assert len(results) == 0


# ── 分类查询测试 ──────────────────────────────────

class TestGetCategories:

    def test_get_categories(self, seeded_db):
        """测试获取所有分类"""
        categories = ProductService.get_categories(seeded_db)
        assert set(categories) == {"手机", "电脑", "配件"}

    def test_get_categories_empty(self, db_session):
        """测试空数据库的分类"""
        categories = ProductService.get_categories(db_session)
        assert categories == []
