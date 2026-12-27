<template>
  <div class="search-view">
    <AppHeader>
      <SearchBar
        v-model="query"
        autofocus
        placeholder="ej: Incakola de 1L"
        label="Buscar producto"
        @submit="submitSearch"
      />
    </AppHeader>

    <div class="search-view__body" />

    <div class="search-view__footer">
      <button
        type="button"
        class="search-submit"
        aria-label="Buscar"
        @click="submitSearch"
      >
        Buscar
      </button>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import AppHeader from '../components/AppHeader.vue'
import SearchBar from '../components/SearchBar.vue'

const router = useRouter()
const query = ref('')

function submitSearch() {
  const term = query.value.trim()
  router.push({
    name: 'search-results',
    query: term ? { q: term } : {},
  })
}
</script>

<style scoped>
.search-view {
  display: flex;
  flex-direction: column;
  min-height: 100dvh;
}

.search-view__body {
  flex: 1;
}

.search-view__footer {
  position: sticky;
  bottom: 0;
  padding: 12px 16px calc(12px + env(safe-area-inset-bottom));
  background: var(--surface);
  border-top: 1px solid var(--line);
}

.search-submit {
  width: 100%;
  min-height: 48px;
  border: 0;
  border-radius: var(--radius-sm);
  background: #111827;
  color: #ffffff;
  font-size: 1rem;
  font-weight: 700;
}

.search-submit:hover {
  background: #1f2937;
}

@media (min-width: 640px) {
  .search-view__footer {
    display: flex;
    justify-content: flex-end;
    padding: 16px 24px;
  }

  .search-submit {
    width: 220px;
  }
}
</style>
