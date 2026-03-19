from sqlalchemy.orm import Session
from sqlalchemy import or_
from typing import Optional
from app.models.product import Product
from app.schemas.product import ProductCreate, ProductUpdate


class ProductService:
    """产品业务逻辑服务层"""

    @staticmethod
    def get_products(
        db: Session,
        page: int = 1,
        page_size: int = 10,
        category: Optional[str] = None,
        is_active: Optional[bool] = None,
    ) -> tuple[list[Product], int]:
        """获取产品列表（分页）"""
        query = db.query(Product)

        if category:
            query = query.filter(Product.category == category)
        if is_active is not None:
            query = query.filter(Product.is_active == is_active)

        total = query.count()
        items = (
            query.order_by(Product.created_at.desc())
            .offset((page - 1) * page_size)
            .limit(page_size)
            .all()
        )
        return items, total

    @staticmethod
    def get_product_by_id(db: Session, product_id: int) -> Optional[Product]:
        """根据 ID 获取产品"""
        return db.query(Product).filter(Product.id == product_id).first()

    @staticmethod
    def create_product(db: Session, product_data: ProductCreate) -> Product:
        """创建产品"""
        db_product = Product(**product_data.model_dump())
        db.add(db_product)
        db.commit()
        db.refresh(db_product)
        return db_product

    @staticmethod
    def update_product(
        db: Session, product_id: int, product_data: ProductUpdate
    ) -> Optional[Product]:
        """更新产品"""
        db_product = db.query(Product).filter(Product.id == product_id).first()
        if not db_product:
            return None

        update_data = product_data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_product, field, value)

        db.commit()
        db.refresh(db_product)
        return db_product

    @staticmethod
    def delete_product(db: Session, product_id: int) -> bool:
        """删除产品"""
        db_product = db.query(Product).filter(Product.id == product_id).first()
        if not db_product:
            return False
        db.delete(db_product)
        db.commit()
        return True

    @staticmethod
    def search_products(db: Session, keyword: str) -> list[Product]:
        """搜索产品（名称/描述模糊匹配）"""
        return (
            db.query(Product)
            .filter(
                or_(
                    Product.name.contains(keyword),
                    Product.description.contains(keyword),
                )
            )
            .all()
        )

    @staticmethod
    def get_categories(db: Session) -> list[str]:
        """获取所有分类"""
        results = db.query(Product.category).distinct().all()
        return [r[0] for r in results]
