<template>
  <div class="product-card" :class="{ inactive: !product.is_active }">
    <div class="card-header">
      <span class="category-badge">{{ product.category }}</span>
      <span class="status-dot" :class="product.is_active ? 'active' : 'inactive'" />
    </div>
    <div class="card-body">
      <h3 class="product-name">{{ product.name }}</h3>
      <p class="product-desc">{{ product.description || '暂无描述' }}</p>
      <div class="product-meta">
        <span class="price">¥{{ product.price.toFixed(2) }}</span>
        <span class="stock" :class="{ low: product.stock < 10 }">
          库存: {{ product.stock }}
        </span>
      </div>
    </div>
    <div class="card-actions">
      <button class="btn btn-edit" @click="$emit('edit', product)">编辑</button>
      <button class="btn btn-delete" @click="$emit('delete', product.id)">删除</button>
    </div>
  </div>
</template>

<script setup>
defineProps({
  product: { type: Object, required: true },
})
defineEmits(['edit', 'delete'])
</script>

<style scoped>
.product-card {
  background: #fff;
  border: 1px solid #e8e8e8;
  border-radius: 12px;
  padding: 20px;
  transition: box-shadow 0.2s, transform 0.2s;
}
.product-card:hover {
  box-shadow: 0 8px 24px rgba(0,0,0,0.08);
  transform: translateY(-2px);
}
.product-card.inactive {
  opacity: 0.6;
}
.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12px;
}
.category-badge {
  background: #f0f5ff;
  color: #2f54eb;
  padding: 2px 10px;
  border-radius: 20px;
  font-size: 12px;
  font-weight: 500;
}
.status-dot {
  width: 8px; height: 8px;
  border-radius: 50%;
}
.status-dot.active { background: #52c41a; }
.status-dot.inactive { background: #ff4d4f; }
.product-name {
  font-size: 18px;
  font-weight: 600;
  margin: 0 0 6px;
  color: #1a1a2e;
}
.product-desc {
  font-size: 13px;
  color: #8c8c8c;
  margin: 0 0 14px;
  line-height: 1.5;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}
.product-meta {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 16px;
}
.price {
  font-size: 22px;
  font-weight: 700;
  color: #cf1322;
}
.stock {
  font-size: 13px;
  color: #595959;
}
.stock.low {
  color: #ff4d4f;
  font-weight: 600;
}
.card-actions {
  display: flex;
  gap: 8px;
}
.btn {
  flex: 1;
  padding: 8px 0;
  border: none;
  border-radius: 8px;
  font-size: 13px;
  font-weight: 500;
  cursor: pointer;
  transition: background 0.2s;
}
.btn-edit {
  background: #f0f5ff;
  color: #2f54eb;
}
.btn-edit:hover { background: #d6e4ff; }
.btn-delete {
  background: #fff1f0;
  color: #cf1322;
}
.btn-delete:hover { background: #ffccc7; }
</style>
