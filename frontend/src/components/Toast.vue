<template>
  <Teleport to="body">
    <Transition name="toast">
      <div
        v-if="visible"
        :class="[
          'fixed top-20 left-1/2 transform -translate-x-1/2 z-50',
          'px-6 py-3 rounded-lg shadow-lg',
          'flex items-center gap-3',
          'max-w-md',
          typeClass
        ]"
      >
        <span class="text-xl">{{ icon }}</span>
        <span class="text-sm font-medium">{{ message }}</span>
      </div>
    </Transition>
  </Teleport>
</template>

<script setup lang="ts">
import { ref, computed, watch } from 'vue'

const props = defineProps<{
  message: string
  type?: 'success' | 'error' | 'warning' | 'info'
  duration?: number
  show: boolean
}>()

const emit = defineEmits<{
  (e: 'update:show', value: boolean): void
}>()

const visible = ref(props.show)

const icon = computed(() => {
  switch (props.type) {
    case 'success': return '✓'
    case 'error': return '✗'
    case 'warning': return '⚠'
    default: return 'ℹ'
  }
})

const typeClass = computed(() => {
  switch (props.type) {
    case 'success': return 'bg-green-500 text-white'
    case 'error': return 'bg-red-500 text-white'
    case 'warning': return 'bg-yellow-500 text-white'
    default: return 'bg-blue-500 text-white'
  }
})

watch(() => props.show, (newVal) => {
  visible.value = newVal
  if (newVal) {
    setTimeout(() => {
      visible.value = false
      emit('update:show', false)
    }, props.duration || 3000)
  }
})
</script>

<style scoped>
.toast-enter-active,
.toast-leave-active {
  transition: all 0.3s ease;
}

.toast-enter-from {
  opacity: 0;
  transform: translate(-50%, -20px);
}

.toast-leave-to {
  opacity: 0;
  transform: translate(-50%, -20px);
}
</style>