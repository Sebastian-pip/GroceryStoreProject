<template>
  <RouterLink class="category-card" :to="`/categorias/${category.slug}`">
    <span
      class="category-card__icon"
      :style="{ backgroundColor: presentation.color }"
    >
      <component
        :is="iconComponent"
        :size="34"
        :stroke-width="1.8"
        aria-hidden="true"
      />
    </span>
    <span class="category-card__name">{{ category.nombre }}</span>
    <ChevronRight class="category-card__arrow" :size="20" aria-hidden="true" />
  </RouterLink>
</template>

<script setup>
import { ChevronRight } from 'lucide-vue-next'
import { computed } from 'vue'
import {
  getCategoryPresentation,
  getIconComponent,
} from '../data/categoryIcons'

const props = defineProps({
  category: { type: Object, required: true },
})

const presentation = computed(() =>
  getCategoryPresentation(props.category.slug, props.category.nombre),
)
const iconComponent = computed(() => getIconComponent(presentation.value.icono))
</script>

<style scoped>
.category-card {
  display: flex;
  align-items: center;
  gap: 14px;
  min-height: 92px;
  padding: 14px 16px;
  border: 1px solid var(--line);
  border-radius: var(--radius-md);
  background: var(--surface);
  box-shadow: var(--shadow-sm);
  transition: border-color 0.15s ease, box-shadow 0.15s ease, transform 0.15s ease;
}

.category-card:hover {
  border-color: #b7d8c4;
  box-shadow: var(--shadow-md);
  transform: translateY(-1px);
}

.category-card__icon {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  flex: 0 0 58px;
  width: 58px;
  height: 58px;
  border-radius: var(--radius-sm);
  color: var(--green-900);
}

.category-card__name {
  flex: 1;
  min-width: 0;
  font-size: 1rem;
  font-weight: 700;
  letter-spacing: -0.01em;
}

.category-card__arrow {
  flex: 0 0 auto;
  color: var(--muted);
}
</style>
