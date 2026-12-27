<template>
  <article class="product-card" :class="`product-card--${variant}`">
    <div
      class="product-card__visual"
      :style="{ backgroundColor: presentation.color }"
    >
      <component
        :is="iconComponent"
        :size="32"
        :stroke-width="1.8"
        aria-hidden="true"
      />
      <span
        v-if="statusLabel"
        class="product-card__badge"
        :class="`product-card__badge--${severity}`"
      >
        {{ statusLabel }}
      </span>
    </div>
    <div class="product-card__body">
      <p v-if="subtitle" class="product-card__meta">{{ subtitle }}</p>
      <h3 class="product-card__name">{{ product.nombre }}</h3>
      <p
        v-if="formattedDate"
        class="product-card__expiration"
        :class="{ 'is-alert': isAlert, 'is-expired': severity === 'expired' }"
      >
        F.V: {{ formattedDate }}
      </p>
      <p class="product-card__price">{{ formattedPrice }}</p>
    </div>
  </article>
</template>

<script setup>
import { computed } from 'vue'
import {
  getCategoryPresentation,
  getIconComponent,
} from '../data/categoryIcons'
import {
  formatExpirationDate,
  formatPrice,
  getExpirationSeverity,
} from '../utils/format'

const props = defineProps({
  product: { type: Object, required: true },
  variant: { type: String, default: 'list' },
})

const presentation = computed(() =>
  getCategoryPresentation(props.product.categoria, props.product.categoriaNombre || ''),
)
const iconComponent = computed(() => getIconComponent(presentation.value.icono))
const subtitle = computed(() =>
  [props.product.marca, props.product.categoriaNombre]
    .filter(Boolean)
    .join(' · '),
)
const formattedDate = computed(() =>
  formatExpirationDate(props.product.fechaVencimiento),
)
const formattedPrice = computed(() => formatPrice(props.product.precio))
const severity = computed(() =>
  getExpirationSeverity(props.product.fechaVencimiento),
)
const isAlert = computed(() => severity.value !== 'normal')
const statusLabel = computed(() => {
  if (severity.value === 'expired') return 'Vencido'
  if (severity.value === 'soon') return 'Por vencer'
  return ''
})
</script>

<style scoped>
.product-card {
  display: flex;
  flex-direction: column;
  overflow: hidden;
  border: 1px solid var(--line);
  border-radius: var(--radius-md);
  background: var(--surface);
  box-shadow: var(--shadow-sm);
}

.product-card__visual {
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;
  height: 104px;
  color: var(--green-900);
}

.product-card__badge {
  position: absolute;
  top: 8px;
  right: 8px;
  padding: 3px 8px;
  border-radius: 999px;
  font-size: 0.68rem;
  font-weight: 700;
  letter-spacing: 0.01em;
}

.product-card__badge--soon {
  background: var(--expiring-bg);
  color: #9a5400;
}

.product-card__badge--expired {
  background: var(--expired-bg);
  color: var(--expired);
}

.product-card__body {
  display: flex;
  flex-direction: column;
  flex: 1;
  gap: 4px;
  padding: 12px 14px 14px;
}

.product-card__meta {
  font-size: 0.75rem;
  color: var(--muted);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.product-card__name {
  font-size: 0.95rem;
  font-weight: 700;
  line-height: 1.3;
  min-height: 2.6em;
}

.product-card__expiration {
  font-size: 0.8rem;
  font-weight: 600;
  color: var(--muted);
}

.product-card__expiration.is-alert {
  color: var(--expiring);
}

.product-card__expiration.is-expired {
  color: var(--expired);
}

.product-card__price {
  margin-top: auto;
  padding-top: 6px;
  font-size: 1.05rem;
  font-weight: 800;
  color: var(--green-900);
}

.product-card--carousel .product-card__visual {
  height: 96px;
}
</style>
