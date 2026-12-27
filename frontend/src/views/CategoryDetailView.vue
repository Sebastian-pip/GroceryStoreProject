<template>
  <div>
    <AppHeader :title="category?.nombre || 'Categoría'" />

    <p v-if="loading" class="status-message">Cargando productos...</p>
    <p v-else-if="error" class="status-message status-message--error" role="alert">
      {{ error }}
    </p>

    <template v-else-if="category">
      <div class="category-search">
        <SearchBar
          v-model="query"
          :placeholder="`Buscar en ${category.nombre}`"
          :label="`Buscar en ${category.nombre}`"
        />
      </div>

      <EmptyState
        v-if="!products.length"
        title="Esta categoría aún no tiene productos"
        description="Pronto agregaremos productos aquí."
      />
      <EmptyState
        v-else-if="!filteredProducts.length"
        title="No hay coincidencias"
        description="Prueba con otro nombre o marca."
      />
      <div v-else class="product-grid">
        <ProductCard
          v-for="product in filteredProducts"
          :key="product.id"
          :product="product"
        />
      </div>
    </template>

    <EmptyState
      v-else
      title="Categoría no encontrada"
      description="Regresa al listado de categorías para elegir otra."
    />
  </div>
</template>

<script setup>
import { onMounted, ref, watch } from 'vue'
import AppHeader from '../components/AppHeader.vue'
import EmptyState from '../components/EmptyState.vue'
import ProductCard from '../components/ProductCard.vue'
import SearchBar from '../components/SearchBar.vue'
import {
  getCategoryBySlug,
  getProductsByCategory,
  searchProducts,
} from '../services/productService'

const props = defineProps({
  nombre: { type: String, required: true },
})

const query = ref('')
const category = ref(null)
const products = ref([])
const filteredProducts = ref([])
const loading = ref(true)
const error = ref('')

async function loadCategory() {
  loading.value = true
  error.value = ''
  query.value = ''
  try {
    category.value = await getCategoryBySlug(props.nombre)
    products.value = category.value
      ? await getProductsByCategory(category.value.slug)
      : []
    filteredProducts.value = products.value
  } catch (err) {
    error.value = 'No se pudieron cargar los productos de esta categoría.'
    console.error(err)
  } finally {
    loading.value = false
  }
}

watch(() => props.nombre, loadCategory, { immediate: true })

watch([query, products], async () => {
  filteredProducts.value = await searchProducts(query.value, products.value)
})
</script>

<style scoped>
.category-search {
  padding: 16px 16px 4px;
}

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
  .category-search {
    padding: 20px 24px 4px;
  }

  .status-message {
    padding: 20px 24px;
  }
}
</style>
