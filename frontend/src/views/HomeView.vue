<template>
  <main>
    <section class="home-banner">
      <div class="home-banner__glow home-banner__glow--one" aria-hidden="true" />
      <div class="home-banner__glow home-banner__glow--two" aria-hidden="true" />
      <div class="home-banner__content">
        <p class="home-banner__eyebrow">Tu bodega de confianza</p>
        <h1>Abarrotes Mia</h1>
      </div>
    </section>

    <div class="home-search">
      <SearchBar mode="navigate" placeholder="Buscar producto" />
    </div>

    <p v-if="error" class="status-message status-message--error" role="alert">
      {{ error }}
    </p>

    <section class="section">
      <div class="section-heading">
        <h2>Categorías</h2>
        <RouterLink
          class="section-heading__arrow"
          to="/categorias"
          aria-label="Ver todas las categorías"
        >
          <ChevronRight :size="20" aria-hidden="true" />
        </RouterLink>
      </div>
      <p v-if="loading" class="status-message">Cargando categorías...</p>
      <div v-else class="carousel carousel--categories">
        <CategoryCircle
          v-for="category in categories"
          :key="category.slug"
          :category="category"
        />
      </div>
    </section>

    <section class="section">
      <div class="section-heading">
        <h2>Próximos a vencer</h2>
      </div>
      <p v-if="loading" class="status-message">Cargando productos...</p>
      <EmptyState
        v-else-if="!expiringProducts.length"
        title="Nada por vencer"
        description="Todos los productos están al día."
      />
      <div v-else class="carousel carousel--products">
        <ProductCard
          v-for="product in expiringProducts"
          :key="product.id"
          :product="product"
          variant="carousel"
        />
      </div>
    </section>
  </main>
</template>

<script setup>
import { ChevronRight } from 'lucide-vue-next'
import { onMounted, ref } from 'vue'
import CategoryCircle from '../components/CategoryCircle.vue'
import EmptyState from '../components/EmptyState.vue'
import ProductCard from '../components/ProductCard.vue'
import SearchBar from '../components/SearchBar.vue'
import { getCategories, getExpiringSoon } from '../services/productService'

const categories = ref([])
const expiringProducts = ref([])
const loading = ref(true)
const error = ref('')

onMounted(async () => {
  try {
    const [categoryData, expiringData] = await Promise.all([
      getCategories(),
      getExpiringSoon(),
    ])
    categories.value = categoryData
    expiringProducts.value = expiringData
  } catch (err) {
    error.value = 'No se pudo conectar con el servidor. Verifica que el backend esté encendido.'
    console.error(err)
  } finally {
    loading.value = false
  }
})
</script>

<style scoped>
.home-banner {
  position: relative;
  overflow: hidden;
  padding: 40px 16px 46px;
  background: linear-gradient(135deg, #0e5c34 0%, #157347 55%, #27a05f 100%);
  color: #ffffff;
}

.home-banner__content {
  position: relative;
  z-index: 1;
  max-width: var(--container-max);
  margin: 0 auto;
}

.home-banner__eyebrow {
  margin-bottom: 6px;
  font-size: 0.8rem;
  font-weight: 600;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: rgba(255, 255, 255, 0.85);
}

.home-banner h1 {
  font-size: 2rem;
  font-weight: 800;
  letter-spacing: -0.03em;
  line-height: 1.1;
}

.home-banner__glow {
  position: absolute;
  border-radius: 999px;
  background: rgba(255, 255, 255, 0.09);
}

.home-banner__glow--one {
  width: 190px;
  height: 190px;
  top: -70px;
  right: -40px;
}

.home-banner__glow--two {
  width: 120px;
  height: 120px;
  bottom: -60px;
  left: 18%;
}

.home-search {
  padding: 0 16px;
  margin-top: -16px;
  position: relative;
  z-index: 2;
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
  .home-banner {
    padding: 56px 24px 60px;
  }

  .home-banner h1 {
    font-size: 2.75rem;
  }

  .home-search {
    padding: 0 24px;
    margin-top: -20px;
  }

  .status-message {
    padding: 16px 24px;
  }
}
</style>
