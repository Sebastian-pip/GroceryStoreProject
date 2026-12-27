<template>
  <div>
    <AppHeader title="Categorías" />
    <p v-if="loading" class="status-message">Cargando categorías...</p>
    <p v-else-if="error" class="status-message status-message--error" role="alert">
      {{ error }}
    </p>
    <div v-else class="category-grid">
      <CategoryCard
        v-for="category in categories"
        :key="category.slug"
        :category="category"
      />
    </div>
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue'
import AppHeader from '../components/AppHeader.vue'
import CategoryCard from '../components/CategoryCard.vue'
import { getCategories } from '../services/productService'

const categories = ref([])
const loading = ref(true)
const error = ref('')

onMounted(async () => {
  try {
    categories.value = await getCategories()
  } catch (err) {
    error.value = 'No se pudieron cargar las categorías.'
    console.error(err)
  } finally {
    loading.value = false
  }
})
</script>

<style scoped>
.status-message {
  padding: 16px;
  color: var(--muted);
  font-size: 0.92rem;
}

.status-message--error {
  margin: 16px;
  border-radius: var(--radius-sm);
  background: var(--expired-bg);
  color: var(--expired);
}

@media (min-width: 640px) {
  .status-message {
    padding: 20px 24px;
  }
}
</style>
