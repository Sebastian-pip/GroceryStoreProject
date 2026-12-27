<template>
  <RouterLink class="category-circle" :to="`/categorias/${category.slug}`">
    <span
      class="category-circle__badge"
      :style="{ backgroundColor: presentation.color }"
    >
      <component
        :is="iconComponent"
        :size="28"
        :stroke-width="1.9"
        aria-hidden="true"
      />
    </span>
    <span class="category-circle__name">{{ category.nombre }}</span>
  </RouterLink>
</template>

<script setup>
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
.category-circle {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 8px;
  width: 82px;
  text-align: center;
}

.category-circle__badge {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 68px;
  height: 68px;
  border-radius: 999px;
  color: var(--green-900);
  box-shadow: var(--shadow-sm);
}

.category-circle__name {
  font-size: 0.8rem;
  font-weight: 600;
  color: var(--ink);
  line-height: 1.25;
}

.category-circle:hover .category-circle__badge {
  box-shadow: var(--shadow-md);
}
</style>
