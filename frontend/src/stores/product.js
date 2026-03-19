import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { productApi } from '../api/product'

export const useProductStore = defineStore('product', () => {
  // ── State ────────────────────────────
  const products = ref([])
  const total = ref(0)
  const page = ref(1)
  const pageSize = ref(10)
  const loading = ref(false)
  const error = ref(null)
  const categories = ref([])
  const currentCategory = ref(null)
  const searchKeyword = ref('')

  // ── Getters ──────────────────────────
  const totalPages = computed(() => Math.ceil(total.value / pageSize.value))
  const activeProducts = computed(() => products.value.filter(p => p.is_active))
  const hasProducts = computed(() => products.value.length > 0)

  // ── Actions ──────────────────────────
  async function fetchProducts() {
    loading.value = true
    error.value = null
    try {
      const params = { page: page.value, page_size: pageSize.value }
      if (currentCategory.value) params.category = currentCategory.value

      const { data } = await productApi.getProducts(params)
      products.value = data.items
      total.value = data.total
    } catch (err) {
      error.value = err.response?.data?.detail || '获取产品列表失败'
    } finally {
      loading.value = false
    }
  }

  async function createProduct(productData) {
    loading.value = true
    error.value = null
    try {
      await productApi.createProduct(productData)
      await fetchProducts()
      return true
    } catch (err) {
      error.value = err.response?.data?.detail || '创建产品失败'
      return false
    } finally {
      loading.value = false
    }
  }

  async function updateProduct(id, productData) {
    loading.value = true
    error.value = null
    try {
      await productApi.updateProduct(id, productData)
      await fetchProducts()
      return true
    } catch (err) {
      error.value = err.response?.data?.detail || '更新产品失败'
      return false
    } finally {
      loading.value = false
    }
  }

  async function deleteProduct(id) {
    loading.value = true
    error.value = null
    try {
      await productApi.deleteProduct(id)
      await fetchProducts()
      return true
    } catch (err) {
      error.value = err.response?.data?.detail || '删除产品失败'
      return false
    } finally {
      loading.value = false
    }
  }

  async function searchProducts(keyword) {
    if (!keyword.trim()) {
      searchKeyword.value = ''
      return fetchProducts()
    }
    loading.value = true
    error.value = null
    searchKeyword.value = keyword
    try {
      const { data } = await productApi.searchProducts(keyword)
      products.value = data
      total.value = data.length
    } catch (err) {
      error.value = err.response?.data?.detail || '搜索失败'
    } finally {
      loading.value = false
    }
  }

  async function fetchCategories() {
    try {
      const { data } = await productApi.getCategories()
      categories.value = data
    } catch {
      // silent
    }
  }

  function setPage(newPage) {
    page.value = newPage
    fetchProducts()
  }

  function setCategory(category) {
    currentCategory.value = category
    page.value = 1
    fetchProducts()
  }

  return {
    products, total, page, pageSize, loading, error,
    categories, currentCategory, searchKeyword,
    totalPages, activeProducts, hasProducts,
    fetchProducts, createProduct, updateProduct,
    deleteProduct, searchProducts, fetchCategories,
    setPage, setCategory,
  }
})
