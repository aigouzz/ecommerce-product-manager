<template>
  <div class="dashboard">
    <!-- 顶栏 -->
    <header class="top-bar">
      <div class="brand">
        <span class="logo">🛒</span>
        <h1>产品管理</h1>
      </div>
      <div class="top-actions">
        <div class="search-box">
          <input
            v-model="keyword"
            placeholder="搜索产品..."
            @keyup.enter="handleSearch"
          />
          <button class="search-btn" @click="handleSearch">搜索</button>
          <button v-if="store.searchKeyword" class="clear-btn" @click="clearSearch">清除</button>
        </div>
        <button class="btn-add" @click="showForm = true">+ 添加产品</button>
      </div>
    </header>

    <!-- 统计卡片 -->
    <div class="stats">
      <div class="stat-card">
        <span class="stat-value">{{ store.total }}</span>
        <span class="stat-label">全部产品</span>
      </div>
      <div class="stat-card">
        <span class="stat-value">{{ store.activeProducts.length }}</span>
        <span class="stat-label">已上架</span>
      </div>
      <div class="stat-card">
        <span class="stat-value">{{ store.categories.length }}</span>
        <span class="stat-label">分类数</span>
      </div>
    </div>

    <!-- 分类筛选 -->
    <div class="filters" v-if="store.categories.length > 0">
      <button
        :class="['filter-btn', { active: !store.currentCategory }]"
        @click="store.setCategory(null)"
      >
        全部
      </button>
      <button
        v-for="cat in store.categories"
        :key="cat"
        :class="['filter-btn', { active: store.currentCategory === cat }]"
        @click="store.setCategory(cat)"
      >
        {{ cat }}
      </button>
    </div>

    <!-- 错误提示 -->
    <div v-if="store.error" class="error-bar">
      {{ store.error }}
    </div>

    <!-- 产品列表 -->
    <ProductList
      :products="store.products"
      :loading="store.loading"
      :has-products="store.hasProducts"
      :page="store.page"
      :total-pages="store.totalPages"
      @edit="openEdit"
      @delete="handleDelete"
      @page-change="store.setPage"
    />

    <!-- 表单弹窗 -->
    <ProductForm
      v-if="showForm"
      :product="editingProduct"
      @submit="handleFormSubmit"
      @close="closeForm"
    />
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useProductStore } from '../stores/product'
import ProductList from '../components/ProductList.vue'
import ProductForm from '../components/ProductForm.vue'

const store = useProductStore()
const showForm = ref(false)
const editingProduct = ref(null)
const keyword = ref('')

onMounted(() => {
  store.fetchProducts()
  store.fetchCategories()
})

function handleSearch() {
  store.searchProducts(keyword.value)
}

function clearSearch() {
  keyword.value = ''
  store.searchProducts('')
}

function openEdit(product) {
  editingProduct.value = product
  showForm.value = true
}

function closeForm() {
  showForm.value = false
  editingProduct.value = null
}

async function handleFormSubmit(data) {
  let ok
  if (editingProduct.value) {
    ok = await store.updateProduct(editingProduct.value.id, data)
  } else {
    ok = await store.createProduct(data)
  }
  if (ok) {
    closeForm()
    store.fetchCategories()
  }
}

async function handleDelete(id) {
  if (!confirm('确定要删除该产品吗？')) return
  await store.deleteProduct(id)
  store.fetchCategories()
}
</script>

<style scoped>
.dashboard {
  max-width: 1200px;
  margin: 0 auto;
  padding: 24px 32px;
}
.top-bar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 28px;
}
.brand {
  display: flex;
  align-items: center;
  gap: 12px;
}
.logo { font-size: 28px; }
.brand h1 {
  font-size: 24px;
  font-weight: 700;
  color: #1a1a2e;
  margin: 0;
}
.top-actions {
  display: flex;
  gap: 12px;
  align-items: center;
}
.search-box {
  display: flex;
  gap: 6px;
}
.search-box input {
  padding: 9px 14px;
  border: 1px solid #d9d9d9;
  border-radius: 8px;
  font-size: 14px;
  width: 220px;
  outline: none;
}
.search-box input:focus { border-color: #2f54eb; }
.search-btn, .clear-btn {
  padding: 9px 16px;
  border: 1px solid #d9d9d9;
  border-radius: 8px;
  background: #fff;
  cursor: pointer;
  font-size: 13px;
}
.search-btn:hover { background: #f5f5f5; }
.clear-btn { color: #ff4d4f; border-color: #ffccc7; }
.btn-add {
  padding: 10px 22px;
  background: #2f54eb;
  color: #fff;
  border: none;
  border-radius: 8px;
  font-size: 14px;
  font-weight: 500;
  cursor: pointer;
}
.btn-add:hover { background: #1d39c4; }

.stats {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 16px;
  margin-bottom: 24px;
}
.stat-card {
  background: #f8f9ff;
  border-radius: 12px;
  padding: 20px;
  text-align: center;
}
.stat-value {
  display: block;
  font-size: 32px;
  font-weight: 700;
  color: #2f54eb;
}
.stat-label {
  font-size: 13px;
  color: #8c8c8c;
  margin-top: 4px;
}

.filters {
  display: flex;
  gap: 8px;
  margin-bottom: 24px;
  flex-wrap: wrap;
}
.filter-btn {
  padding: 6px 18px;
  border: 1px solid #d9d9d9;
  border-radius: 20px;
  background: #fff;
  font-size: 13px;
  cursor: pointer;
  transition: all 0.2s;
}
.filter-btn.active {
  background: #2f54eb;
  color: #fff;
  border-color: #2f54eb;
}
.filter-btn:hover:not(.active) { background: #f5f5f5; }

.error-bar {
  background: #fff2f0;
  border: 1px solid #ffccc7;
  color: #cf1322;
  padding: 10px 16px;
  border-radius: 8px;
  margin-bottom: 16px;
  font-size: 14px;
}
</style>
