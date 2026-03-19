<template>
  <div class="form-overlay" @click.self="$emit('close')">
    <div class="form-modal">
      <h2>{{ isEditing ? '编辑产品' : '添加产品' }}</h2>
      <div class="form-grid">
        <div class="form-group full">
          <label>产品名称 *</label>
          <input v-model="form.name" placeholder="输入产品名称" />
        </div>
        <div class="form-group full">
          <label>产品描述</label>
          <textarea v-model="form.description" rows="3" placeholder="输入产品描述" />
        </div>
        <div class="form-group">
          <label>价格 (¥) *</label>
          <input v-model.number="form.price" type="number" step="0.01" min="0.01" placeholder="0.00" />
        </div>
        <div class="form-group">
          <label>库存</label>
          <input v-model.number="form.stock" type="number" min="0" placeholder="0" />
        </div>
        <div class="form-group">
          <label>分类</label>
          <input v-model="form.category" placeholder="产品分类" />
        </div>
        <div class="form-group">
          <label>状态</label>
          <label class="toggle">
            <input type="checkbox" v-model="form.is_active" />
            <span>{{ form.is_active ? '已上架' : '已下架' }}</span>
          </label>
        </div>
        <div class="form-group full">
          <label>图片链接</label>
          <input v-model="form.image_url" placeholder="https://..." />
        </div>
      </div>
      <div class="form-actions">
        <button class="btn btn-cancel" @click="$emit('close')">取消</button>
        <button class="btn btn-submit" @click="handleSubmit" :disabled="!isValid">
          {{ isEditing ? '保存修改' : '创建产品' }}
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { reactive, computed } from 'vue'

const props = defineProps({
  product: { type: Object, default: null },
})
const emit = defineEmits(['submit', 'close'])

const isEditing = computed(() => !!props.product)

const form = reactive({
  name: props.product?.name || '',
  description: props.product?.description || '',
  price: props.product?.price || null,
  stock: props.product?.stock ?? 0,
  category: props.product?.category || '未分类',
  image_url: props.product?.image_url || '',
  is_active: props.product?.is_active ?? true,
})

const isValid = computed(() => form.name.trim() && form.price > 0)

function handleSubmit() {
  if (!isValid.value) return
  emit('submit', { ...form })
}
</script>

<style scoped>
.form-overlay {
  position: fixed; inset: 0;
  background: rgba(0,0,0,0.4);
  display: flex; align-items: center; justify-content: center;
  z-index: 1000;
}
.form-modal {
  background: #fff;
  border-radius: 16px;
  padding: 32px;
  width: 560px;
  max-height: 90vh;
  overflow-y: auto;
  box-shadow: 0 20px 60px rgba(0,0,0,0.15);
}
.form-modal h2 {
  margin: 0 0 24px;
  font-size: 22px;
  color: #1a1a2e;
}
.form-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 16px;
}
.form-group.full {
  grid-column: 1 / -1;
}
.form-group label {
  display: block;
  font-size: 13px;
  font-weight: 500;
  color: #595959;
  margin-bottom: 6px;
}
.form-group input,
.form-group textarea {
  width: 100%;
  padding: 10px 14px;
  border: 1px solid #d9d9d9;
  border-radius: 8px;
  font-size: 14px;
  outline: none;
  transition: border-color 0.2s;
  box-sizing: border-box;
  font-family: inherit;
}
.form-group input:focus,
.form-group textarea:focus {
  border-color: #2f54eb;
}
.toggle {
  display: flex; align-items: center; gap: 8px;
  cursor: pointer; font-size: 14px;
}
.toggle input { width: auto; }
.form-actions {
  display: flex;
  justify-content: flex-end;
  gap: 12px;
  margin-top: 28px;
}
.btn {
  padding: 10px 24px;
  border: none;
  border-radius: 8px;
  font-size: 14px;
  font-weight: 500;
  cursor: pointer;
}
.btn-cancel { background: #f5f5f5; color: #595959; }
.btn-cancel:hover { background: #e8e8e8; }
.btn-submit { background: #2f54eb; color: #fff; }
.btn-submit:hover { background: #1d39c4; }
.btn-submit:disabled { opacity: 0.5; cursor: not-allowed; }
</style>
