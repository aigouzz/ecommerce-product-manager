/**
 * Pinia Product Store 单元测试
 */
import { describe, it, expect, beforeEach, vi } from 'vitest'
import { setActivePinia, createPinia } from 'pinia'
import { useProductStore } from '../src/stores/product'

// Mock axios API
vi.mock('../src/api/product', () => ({
  productApi: {
    getProducts: vi.fn(),
    createProduct: vi.fn(),
    updateProduct: vi.fn(),
    deleteProduct: vi.fn(),
    searchProducts: vi.fn(),
    getCategories: vi.fn(),
  },
}))

import { productApi } from '../src/api/product'

describe('Product Store', () => {
  let store

  beforeEach(() => {
    setActivePinia(createPinia())
    store = useProductStore()
    vi.clearAllMocks()
  })

  // ── 初始状态 ────────────────────────────

  describe('初始状态', () => {
    it('应该有正确的默认值', () => {
      expect(store.products).toEqual([])
      expect(store.total).toBe(0)
      expect(store.page).toBe(1)
      expect(store.pageSize).toBe(10)
      expect(store.loading).toBe(false)
      expect(store.error).toBeNull()
      expect(store.categories).toEqual([])
      expect(store.currentCategory).toBeNull()
    })

    it('hasProducts 初始为 false', () => {
      expect(store.hasProducts).toBe(false)
    })

    it('totalPages 初始为 0', () => {
      expect(store.totalPages).toBe(0)
    })
  })

  // ── fetchProducts ───────────────────────

  describe('fetchProducts', () => {
    it('成功获取产品列表', async () => {
      const mockData = {
        items: [
          { id: 1, name: 'iPhone', price: 7999, is_active: true },
          { id: 2, name: 'MacBook', price: 14999, is_active: true },
        ],
        total: 2,
      }
      productApi.getProducts.mockResolvedValue({ data: mockData })

      await store.fetchProducts()

      expect(store.products).toHaveLength(2)
      expect(store.total).toBe(2)
      expect(store.loading).toBe(false)
      expect(store.error).toBeNull()
    })

    it('获取失败时设置错误信息', async () => {
      productApi.getProducts.mockRejectedValue({
        response: { data: { detail: '服务器错误' } },
      })

      await store.fetchProducts()

      expect(store.error).toBe('服务器错误')
      expect(store.loading).toBe(false)
    })

    it('带分类筛选的请求', async () => {
      productApi.getProducts.mockResolvedValue({
        data: { items: [], total: 0 },
      })

      store.currentCategory = '手机'
      await store.fetchProducts()

      expect(productApi.getProducts).toHaveBeenCalledWith({
        params: { page: 1, page_size: 10, category: '手机' },
      })
    })
  })

  // ── createProduct ───────────────────────

  describe('createProduct', () => {
    it('成功创建产品返回 true', async () => {
      productApi.createProduct.mockResolvedValue({ data: { id: 1 } })
      productApi.getProducts.mockResolvedValue({
        data: { items: [], total: 1 },
      })

      const result = await store.createProduct({ name: '新产品', price: 99 })

      expect(result).toBe(true)
      expect(productApi.createProduct).toHaveBeenCalledWith({ name: '新产品', price: 99 })
    })

    it('创建失败返回 false 并设置错误', async () => {
      productApi.createProduct.mockRejectedValue({
        response: { data: { detail: '名称重复' } },
      })

      const result = await store.createProduct({ name: '重复', price: 10 })

      expect(result).toBe(false)
      expect(store.error).toBe('名称重复')
    })
  })

  // ── updateProduct ───────────────────────

  describe('updateProduct', () => {
    it('成功更新产品', async () => {
      productApi.updateProduct.mockResolvedValue({ data: {} })
      productApi.getProducts.mockResolvedValue({
        data: { items: [], total: 0 },
      })

      const result = await store.updateProduct(1, { price: 8999 })

      expect(result).toBe(true)
      expect(productApi.updateProduct).toHaveBeenCalledWith(1, { price: 8999 })
    })

    it('更新失败', async () => {
      productApi.updateProduct.mockRejectedValue({
        response: { data: { detail: '产品不存在' } },
      })

      const result = await store.updateProduct(999, { name: 'x' })

      expect(result).toBe(false)
      expect(store.error).toBe('产品不存在')
    })
  })

  // ── deleteProduct ───────────────────────

  describe('deleteProduct', () => {
    it('成功删除产品', async () => {
      productApi.deleteProduct.mockResolvedValue({})
      productApi.getProducts.mockResolvedValue({
        data: { items: [], total: 0 },
      })

      const result = await store.deleteProduct(1)

      expect(result).toBe(true)
      expect(productApi.deleteProduct).toHaveBeenCalledWith(1)
    })
  })

  // ── searchProducts ──────────────────────

  describe('searchProducts', () => {
    it('按关键词搜索', async () => {
      productApi.searchProducts.mockResolvedValue({
        data: [{ id: 1, name: 'iPhone', is_active: true }],
      })

      await store.searchProducts('iPhone')

      expect(store.products).toHaveLength(1)
      expect(store.searchKeyword).toBe('iPhone')
    })

    it('空关键词时重新获取列表', async () => {
      productApi.getProducts.mockResolvedValue({
        data: { items: [], total: 0 },
      })

      await store.searchProducts('')

      expect(productApi.getProducts).toHaveBeenCalled()
      expect(store.searchKeyword).toBe('')
    })
  })

  // ── Computed Getters ────────────────────

  describe('计算属性', () => {
    it('activeProducts 过滤已上架产品', async () => {
      productApi.getProducts.mockResolvedValue({
        data: {
          items: [
            { id: 1, name: 'A', is_active: true },
            { id: 2, name: 'B', is_active: false },
            { id: 3, name: 'C', is_active: true },
          ],
          total: 3,
        },
      })

      await store.fetchProducts()

      expect(store.activeProducts).toHaveLength(2)
    })

    it('totalPages 正确计算', async () => {
      productApi.getProducts.mockResolvedValue({
        data: { items: [], total: 25 },
      })

      await store.fetchProducts()

      expect(store.totalPages).toBe(3) // 25 / 10 = 2.5 → 3
    })
  })

  // ── setPage / setCategory ───────────────

  describe('分页和分类切换', () => {
    beforeEach(() => {
      productApi.getProducts.mockResolvedValue({
        data: { items: [], total: 0 },
      })
    })

    it('setPage 更新页码并重新获取', async () => {
      await store.setPage(3)

      expect(store.page).toBe(3)
      expect(productApi.getProducts).toHaveBeenCalled()
    })

    it('setCategory 切换分类并重置页码', async () => {
      store.page = 5
      await store.setCategory('电脑')

      expect(store.currentCategory).toBe('电脑')
      expect(store.page).toBe(1)
    })
  })
})
