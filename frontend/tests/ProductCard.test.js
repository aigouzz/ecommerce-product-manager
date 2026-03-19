/**
 * ProductCard 组件单元测试
 */
import { describe, it, expect } from 'vitest'
import { mount } from '@vue/test-utils'
import ProductCard from '../src/components/ProductCard.vue'

const mockProduct = {
  id: 1,
  name: 'iPhone 15 Pro',
  description: '最新苹果旗舰手机',
  price: 8999.0,
  stock: 50,
  category: '手机',
  image_url: '',
  is_active: true,
}

describe('ProductCard', () => {
  // ── 渲染测试 ────────────────────────────

  it('正确渲染产品名称', () => {
    const wrapper = mount(ProductCard, { props: { product: mockProduct } })
    expect(wrapper.find('.product-name').text()).toBe('iPhone 15 Pro')
  })

  it('正确渲染产品价格', () => {
    const wrapper = mount(ProductCard, { props: { product: mockProduct } })
    expect(wrapper.find('.price').text()).toBe('¥8999.00')
  })

  it('正确渲染库存信息', () => {
    const wrapper = mount(ProductCard, { props: { product: mockProduct } })
    expect(wrapper.find('.stock').text()).toBe('库存: 50')
  })

  it('正确渲染分类标签', () => {
    const wrapper = mount(ProductCard, { props: { product: mockProduct } })
    expect(wrapper.find('.category-badge').text()).toBe('手机')
  })

  it('正确渲染产品描述', () => {
    const wrapper = mount(ProductCard, { props: { product: mockProduct } })
    expect(wrapper.find('.product-desc').text()).toBe('最新苹果旗舰手机')
  })

  it('无描述时显示默认文本', () => {
    const p = { ...mockProduct, description: '' }
    const wrapper = mount(ProductCard, { props: { product: p } })
    expect(wrapper.find('.product-desc').text()).toBe('暂无描述')
  })

  // ── 状态样式测试 ──────────────────────────

  it('上架产品显示绿色状态点', () => {
    const wrapper = mount(ProductCard, { props: { product: mockProduct } })
    expect(wrapper.find('.status-dot').classes()).toContain('active')
  })

  it('下架产品显示红色状态点', () => {
    const p = { ...mockProduct, is_active: false }
    const wrapper = mount(ProductCard, { props: { product: p } })
    expect(wrapper.find('.status-dot').classes()).toContain('inactive')
  })

  it('下架产品卡片有 inactive 样式', () => {
    const p = { ...mockProduct, is_active: false }
    const wrapper = mount(ProductCard, { props: { product: p } })
    expect(wrapper.find('.product-card').classes()).toContain('inactive')
  })

  it('低库存产品显示警告样式', () => {
    const p = { ...mockProduct, stock: 5 }
    const wrapper = mount(ProductCard, { props: { product: p } })
    expect(wrapper.find('.stock').classes()).toContain('low')
  })

  // ── 事件测试 ────────────────────────────

  it('点击编辑按钮触发 edit 事件', async () => {
    const wrapper = mount(ProductCard, { props: { product: mockProduct } })
    await wrapper.find('.btn-edit').trigger('click')
    expect(wrapper.emitted('edit')).toBeTruthy()
    expect(wrapper.emitted('edit')[0]).toEqual([mockProduct])
  })

  it('点击删除按钮触发 delete 事件', async () => {
    const wrapper = mount(ProductCard, { props: { product: mockProduct } })
    await wrapper.find('.btn-delete').trigger('click')
    expect(wrapper.emitted('delete')).toBeTruthy()
    expect(wrapper.emitted('delete')[0]).toEqual([1])
  })

  // ── 格式化测试 ──────────────────────────

  it('价格保留两位小数', () => {
    const p = { ...mockProduct, price: 100 }
    const wrapper = mount(ProductCard, { props: { product: p } })
    expect(wrapper.find('.price').text()).toBe('¥100.00')
  })

  it('高价格正确格式化', () => {
    const p = { ...mockProduct, price: 99999.5 }
    const wrapper = mount(ProductCard, { props: { product: p } })
    expect(wrapper.find('.price').text()).toBe('¥99999.50')
  })
})
