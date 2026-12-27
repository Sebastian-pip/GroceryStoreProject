<template>
  <button
    v-if="mode === 'navigate'"
    type="button"
    class="search-bar search-bar--navigate"
    :aria-label="label"
    @click="goToSearch"
    @focus="goToSearch"
  >
    <Search :size="20" aria-hidden="true" />
    <span>{{ placeholder }}</span>
  </button>

  <div v-else class="search-bar search-bar--input">
    <label class="sr-only" :for="inputId">{{ label }}</label>
    <Search :size="20" class="search-bar__icon" aria-hidden="true" />
    <input
      :id="inputId"
      ref="inputRef"
      type="search"
      class="search-bar__field"
      :value="modelValue"
      :placeholder="placeholder"
      autocomplete="off"
      @input="onInput"
      @keydown.enter.prevent="emit('submit', modelValue)"
    />
    <button
      v-if="modelValue"
      type="button"
      class="search-bar__clear"
      aria-label="Limpiar búsqueda"
      @click="clear"
    >
      <X :size="18" aria-hidden="true" />
    </button>
  </div>
</template>

<script setup>
import { Search, X } from 'lucide-vue-next'
import { onMounted, ref } from 'vue'
import { useRouter } from 'vue-router'

let nextId = 0
const inputId = `search-input-${++nextId}`

const props = defineProps({
  modelValue: { type: String, default: '' },
  mode: { type: String, default: 'input' },
  placeholder: { type: String, default: 'Buscar producto' },
  label: { type: String, default: 'Buscar producto' },
  autofocus: { type: Boolean, default: false },
  navigateTo: { type: String, default: '/buscar' },
})

const emit = defineEmits(['update:modelValue', 'submit'])
const router = useRouter()
const inputRef = ref(null)

function goToSearch() {
  router.push(props.navigateTo)
}

function onInput(event) {
  emit('update:modelValue', event.target.value)
}

function clear() {
  emit('update:modelValue', '')
  inputRef.value?.focus()
}

onMounted(() => {
  if (props.autofocus && props.mode === 'input') {
    inputRef.value?.focus()
  }
})
</script>

<style scoped>
.search-bar {
  display: flex;
  align-items: center;
  gap: 10px;
  width: 100%;
  min-height: 46px;
  padding: 0 14px;
  border: 1px solid var(--line);
  border-radius: var(--radius-sm);
  background: var(--page);
  color: var(--muted);
  text-align: left;
  transition: border-color 0.15s ease, box-shadow 0.15s ease;
}

.search-bar--navigate:hover,
.search-bar--input:focus-within {
  border-color: var(--green-600);
  box-shadow: 0 0 0 3px rgba(27, 138, 82, 0.12);
}

.search-bar--navigate span {
  font-size: 0.95rem;
}

.search-bar__icon {
  flex: 0 0 auto;
  color: var(--muted);
}

.search-bar__field {
  flex: 1;
  min-width: 0;
  border: 0;
  outline: 0;
  background: transparent;
  color: var(--ink);
  font-size: 0.95rem;
}

.search-bar__field::placeholder {
  color: var(--muted);
}

.search-bar__field::-webkit-search-cancel-button {
  display: none;
}

.search-bar__clear {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 28px;
  height: 28px;
  border: 0;
  border-radius: 999px;
  background: transparent;
  color: var(--muted);
}

.search-bar__clear:hover {
  background: #e5e9e6;
  color: var(--ink);
}
</style>
