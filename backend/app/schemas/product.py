from pydantic import BaseModel, Field, ConfigDict
from typing import Optional
from datetime import datetime


class ProductCreate(BaseModel):
    """创建产品请求体"""
    name: str = Field(..., min_length=1, max_length=200, description="产品名称")
    description: str = Field(default="", max_length=2000, description="产品描述")
    price: float = Field(..., gt=0, description="产品价格")
    stock: int = Field(default=0, ge=0, description="库存数量")
    category: str = Field(default="未分类", max_length=100, description="产品分类")
    image_url: str = Field(default="", max_length=500, description="图片链接")
    is_active: bool = Field(default=True, description="是否上架")


class ProductUpdate(BaseModel):
    """更新产品请求体"""
    name: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = Field(None, max_length=2000)
    price: Optional[float] = Field(None, gt=0)
    stock: Optional[int] = Field(None, ge=0)
    category: Optional[str] = Field(None, max_length=100)
    image_url: Optional[str] = Field(None, max_length=500)
    is_active: Optional[bool] = None


class ProductResponse(BaseModel):
    """产品响应体"""
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    description: str
    price: float
    stock: int
    category: str
    image_url: str
    is_active: bool
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None


class ProductListResponse(BaseModel):
    """产品列表响应体"""
    items: list[ProductResponse]
    total: int
    page: int
    page_size: int
