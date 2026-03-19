import axios from 'axios'

const api = axios.create({
  baseURL: '/api',
  timeout: 10000,
})

export const productApi = {
  /** 获取产品列表 */
  getProducts(params = {}) {
    return api.get('/products', { params })
  },

  /** 获取单个产品 */
  getProduct(id) {
    return api.get(`/products/${id}`)
  },

  /** 创建产品 */
  createProduct(data) {
    return api.post('/products', data)
  },

  /** 更新产品 */
  updateProduct(id, data) {
    return api.put(`/products/${id}`, data)
  },

  /** 删除产品 */
  deleteProduct(id) {
    return api.delete(`/products/${id}`)
  },

  /** 搜索产品 */
  searchProducts(keyword) {
    return api.get('/products/search', { params: { keyword } })
  },

  /** 获取分类列表 */
  getCategories() {
    return api.get('/products/categories')
  },
}

export default api
