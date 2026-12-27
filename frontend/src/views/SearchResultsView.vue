<template>
  <div>
    <AppHeader>
      <SearchBar
        v-model="query"
        placeholder="Buscar producto"
        label="Buscar producto"
        @submit="submitSearch"
      />
    </AppHeader>

    <section class="section">
      <div class="section-heading">
        <h2>Resultados de búsqueda</h2>
      </div>
      <EmptyState
        v-if="!currentTerm"
        title="Escribe un producto para buscar"
        description="Por ejemplo: Incakola de 1L"
      />
      <p v-else-if="loading" class="status-message">Buscando...</p>
      <p v-else-if="error" class="status-message status-message--error" role="alert">
        {{ error }}
      </p>
      <EmptyState
        v-else-if="!results.length"
        title="No encontramos productos"
        description="Intenta con otro nombre, marca o categoría."
      />
      <div v-else class="product-grid">
        <ProductCard
          v-for="product in results"
          :key="product.id"
          :product="product"
        />
      </div>
    </section>
  </div>
</template>

<script setup>
import { computed, ref, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import AppHeader from '../components/AppHeader.vue'
import EmptyState from '../components/EmptyState.vue'
import ProductCard from '../components/ProductCard.vue'
import SearchBar from '../components/SearchBar.vue'
import { searchProducts } from '../services/productService'

const route = useRoute()
const router = useRouter()
const query = ref(String(route.query.q || ''))
const results = ref([])
const loading = ref(false)
const error = ref('')

const currentTerm = computed(() => String(route.query.q || '').trim())

watch(
  () => route.query.q,
  (value) => {
    query.value = String(value || '')
  },
)

watch(
  currentTerm,
  async (term) => {
    if (!term) {
      results.value = []
      error.value = ''
      return
    }
    loading.value = true
    error.value = ''
    try {
      results.value = await searchProducts(term)
    } catch (err) {
      error.value = 'No se pudo realizar la búsqueda.'
      console.error(err)
    } finally {
      loading.value = false
    }
  },
  { immediate: true },
)

function submitSearch() {
  const term = query.value.trim()
  router.push({
    name: 'search-results',
    query: term ? { q: term } : {},
  })
}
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
