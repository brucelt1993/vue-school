<template>
  <div class="flex flex-col items-center justify-center py-12 px-4" :class="containerClass">
    <!-- 图标/插图 -->
    <div
      class="rounded-full flex items-center justify-center mb-6 transition-transform hover:scale-105"
      :class="iconContainerClass"
    >
      <component
        v-if="icon"
        :is="icon"
        :size="iconSize"
        :class="iconColorClass"
      />
      <FileQuestion v-else :size="iconSize" :class="iconColorClass" />
    </div>

    <!-- 标题 -->
    <h3
      class="font-semibold text-center mb-2"
      :class="titleClass"
    >
      {{ title }}
    </h3>

    <!-- 描述 -->
    <p
      v-if="description"
      class="text-center max-w-md mb-6"
      :class="descriptionClass"
    >
      {{ description }}
    </p>

    <!-- 自定义插槽内容 -->
    <div v-if="$slots.default" class="mb-6">
      <slot />
    </div>

    <!-- 操作按钮 -->
    <div v-if="actionText || $slots.action" class="flex gap-3">
      <slot name="action">
        <BaseButton
          v-if="actionText"
          :variant="actionVariant"
          :icon-before="actionIcon"
          @click="handleAction"
        >
          {{ actionText }}
        </BaseButton>
      </slot>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import type { Component } from 'vue'
import { FileQuestion } from 'lucide-vue-next'
import BaseButton from './BaseButton.vue'

interface Props {
  icon?: Component
  title: string
  description?: string
  actionText?: string
  actionIcon?: Component
  actionVariant?: 'primary' | 'secondary' | 'success' | 'danger' | 'warning' | 'ghost' | 'outline'
  size?: 'sm' | 'md' | 'lg'
  variant?: 'default' | 'info' | 'success' | 'warning' | 'error'
}

const props = withDefaults(defineProps<Props>(), {
  actionVariant: 'primary',
  size: 'md',
  variant: 'default'
})

const emit = defineEmits<{
  action: []
}>()

// 容器类
const containerClass = computed(() => {
  const sizeMap = {
    sm: 'py-8',
    md: 'py-12',
    lg: 'py-16'
  }
  return sizeMap[props.size]
})

// 图标尺寸
const iconSize = computed(() => {
  const sizeMap = {
    sm: 32,
    md: 48,
    lg: 64
  }
  return sizeMap[props.size]
})

// 图标容器类
const iconContainerClass = computed(() => {
  const sizeMap = {
    sm: 'w-16 h-16',
    md: 'w-24 h-24',
    lg: 'w-32 h-32'
  }

  const variantMap = {
    default: 'bg-gray-100 dark:bg-gray-700',
    info: 'bg-blue-100 dark:bg-blue-900/30',
    success: 'bg-green-100 dark:bg-green-900/30',
    warning: 'bg-yellow-100 dark:bg-yellow-900/30',
    error: 'bg-red-100 dark:bg-red-900/30'
  }

  return `${sizeMap[props.size]} ${variantMap[props.variant]}`
})

// 图标颜色类
const iconColorClass = computed(() => {
  const variantMap = {
    default: 'text-gray-400 dark:text-gray-500',
    info: 'text-blue-500 dark:text-blue-400',
    success: 'text-green-500 dark:text-green-400',
    warning: 'text-yellow-500 dark:text-yellow-400',
    error: 'text-red-500 dark:text-red-400'
  }
  return variantMap[props.variant]
})

// 标题类
const titleClass = computed(() => {
  const sizeMap = {
    sm: 'text-lg',
    md: 'text-xl',
    lg: 'text-2xl'
  }
  return `${sizeMap[props.size]} text-gray-800 dark:text-gray-100`
})

// 描述类
const descriptionClass = computed(() => {
  const sizeMap = {
    sm: 'text-sm',
    md: 'text-base',
    lg: 'text-lg'
  }
  return `${sizeMap[props.size]} text-gray-600 dark:text-gray-400`
})

const handleAction = () => {
  emit('action')
}
</script>
