<template>
  <div class="empty-state" role="status">
    <span class="empty-state__icon">
      <SearchX :size="36" :stroke-width="1.6" aria-hidden="true" />
    </span>
    <h2 class="empty-state__title">{{ title }}</h2>
    <p v-if="description" class="empty-state__description">
      {{ description }}
    </p>
  </div>
</template>

<script setup>
import { SearchX } from 'lucide-vue-next'

defineProps({
  title: { type: String, default: 'Sin resultados' },
  description: { type: String, default: '' },
})
</script>

<style scoped>
.empty-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 10px;
  padding: 56px 24px;
  text-align: center;
}

.empty-state__icon {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 72px;
  height: 72px;
  border-radius: 999px;
  background: var(--green-100);
  color: var(--green-700);
}

.empty-state__title {
  font-size: 1.05rem;
  font-weight: 700;
}

.empty-state__description {
  max-width: 32ch;
  font-size: 0.9rem;
  color: var(--muted);
}
</style>
