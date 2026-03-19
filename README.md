# 🛒 电商产品管理系统

Vue 3 + FastAPI 全栈电商产品管理系统，包含完整的前后端代码和单元测试。

## 技术栈

### 后端
- **FastAPI** - 高性能 Python Web 框架
- **SQLAlchemy** - ORM 数据库操作
- **SQLite** - 轻量级数据库
- **Pydantic** - 数据验证
- **Pytest** - 单元测试

### 前端
- **Vue 3** - 渐进式 JavaScript 框架（Composition API）
- **Vite** - 构建工具
- **Pinia** - 状态管理
- **Vitest** - 单元测试
- **Axios** - HTTP 客户端

## 项目结构

```
ecommerce-product-manager/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI 入口
│   │   ├── database.py          # 数据库配置
│   │   ├── models/
│   │   │   └── product.py       # 产品数据模型
│   │   ├── schemas/
│   │   │   └── product.py       # Pydantic 验证模型
│   │   ├── routers/
│   │   │   └── product.py       # 产品路由
│   │   ├── services/
│   │   │   └── product.py       # 产品业务逻辑
│   │   └── tests/
│   │       ├── test_product_service.py  # 服务层单元测试
│   │       └── test_product_api.py      # API 单元测试
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── App.vue
│   │   ├── main.js
│   │   ├── api/
│   │   │   └── product.js       # API 请求封装
│   │   ├── stores/
│   │   │   └── product.js       # Pinia 状态管理
│   │   ├── components/
│   │   │   ├── ProductList.vue   # 产品列表
│   │   │   ├── ProductForm.vue   # 产品表单
│   │   │   └── ProductCard.vue   # 产品卡片
│   │   └── views/
│   │       └── Dashboard.vue     # 主面板
│   ├── tests/
│   │   ├── product-store.test.js # Store 单元测试
│   │   └── ProductCard.test.js   # 组件单元测试
│   ├── index.html
│   ├── package.json
│   └── vite.config.js
└── README.md
```

## 快速启动

### 后端

```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

API 文档: http://localhost:8000/docs

### 前端

```bash
cd frontend
npm install
npm run dev
```

访问: http://localhost:5173

## 运行测试

### 后端测试
```bash
cd backend
pytest app/tests/ -v
```

### 前端测试
```bash
cd frontend
npm run test
```

## API 端点

| 方法   | 路径                  | 说明       |
|--------|----------------------|------------|
| GET    | /api/products        | 获取产品列表 |
| GET    | /api/products/{id}   | 获取单个产品 |
| POST   | /api/products        | 创建产品    |
| PUT    | /api/products/{id}   | 更新产品    |
| DELETE | /api/products/{id}   | 删除产品    |
| GET    | /api/products/search | 搜索产品    |
