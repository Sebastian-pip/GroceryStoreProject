<template>
  <header class="app-header">
    <button
      v-if="showBack"
      type="button"
      class="app-header__back"
      aria-label="Volver"
      @click="goBack"
    >
      <ArrowLeft :size="22" :stroke-width="2.2" aria-hidden="true" />
    </button>
    <div class="app-header__content">
      <slot>{{ title }}</slot>
    </div>
    <div class="app-header__actions">
      <slot name="actions" />
    </div>
  </header>
</template>

<script setup>
import { ArrowLeft } from 'lucide-vue-next'
import { useRouter } from 'vue-router'

const props = defineProps({
  title: { type: String, default: '' },
  showBack: { type: Boolean, default: true },
  backTo: { type: String, default: '' },
})

const router = useRouter()

function goBack() {
  if (props.backTo) {
    router.push(props.backTo)
    return
  }
  if (window.history.state?.back) {
    router.back()
  } else {
    router.push('/')
  }
}
</script>

<style scoped>
.app-header {
  position: sticky;
  top: 0;
  z-index: 10;
  display: flex;
  align-items: center;
  gap: 10px;
  min-height: 60px;
  padding: 10px 16px;
  background: var(--surface);
  border-bottom: 1px solid var(--line);
}

.app-header__back {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  flex: 0 0 38px;
  width: 38px;
  height: 38px;
  border: 0;
  border-radius: 999px;
  background: transparent;
  color: var(--ink);
}

.app-header__back:hover {
  background: var(--page);
}

.app-header__content {
  flex: 1;
  min-width: 0;
  font-size: 1.1rem;
  font-weight: 700;
  letter-spacing: -0.01em;
}

.app-header__actions {
  display: flex;
  align-items: center;
  gap: 8px;
}

@media (min-width: 640px) {
  .app-header {
    padding: 12px 24px;
  }
}
</style>
