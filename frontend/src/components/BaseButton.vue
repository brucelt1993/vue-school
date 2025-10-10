<template>
  <button
    :type="type"
    :disabled="disabled || loading"
    :class="buttonClasses"
    @click="handleClick"
  >
    <!-- 加载状态 -->
    <svg
      v-if="loading"
      class="animate-spin -ml-1 mr-2 h-4 w-4"
      :class="iconSizeClass"
      xmlns="http://www.w3.org/2000/svg"
      fill="none"
      viewBox="0 0 24 24"
    >
      <circle
        class="opacity-25"
        cx="12"
        cy="12"
        r="10"
        stroke="currentColor"
        stroke-width="4"
      ></circle>
      <path
        class="opacity-75"
        fill="currentColor"
        d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"
      ></path>
    </svg>

    <!-- 前置图标 -->
    <component
      v-if="iconBefore && !loading"
      :is="iconBefore"
      :size="iconSize"
      class="mr-2"
    />

    <!-- 按钮文本 -->
    <span v-if="$slots.default">
      <slot />
    </span>

    <!-- 后置图标 -->
    <component
      v-if="iconAfter && !loading"
      :is="iconAfter"
      :size="iconSize"
      class="ml-2"
    />
  </button>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import type { Component } from 'vue'

interface Props {
  variant?: 'primary' | 'secondary' | 'success' | 'danger' | 'warning' | 'ghost' | 'outline'
  size?: 'sm' | 'md' | 'lg'
  type?: 'button' | 'submit' | 'reset'
  disabled?: boolean
  loading?: boolean
  iconBefore?: Component
  iconAfter?: Component
  fullWidth?: boolean
}

const props = withDefaults(defineProps<Props>(), {
  variant: 'primary',
  size: 'md',
  type: 'button',
  disabled: false,
  loading: false,
  fullWidth: false
})

const emit = defineEmits<{
  click: [event: MouseEvent]
}>()

// 图标尺寸
const iconSize = computed(() => {
  const sizeMap = {
    sm: 16,
    md: 18,
    lg: 20
  }
  return sizeMap[props.size]
})

const iconSizeClass = computed(() => {
  const sizeMap = {
    sm: 'h-3 w-3',
    md: 'h-4 w-4',
    lg: 'h-5 w-5'
  }
  return sizeMap[props.size]
})

// 按钮样式类
const buttonClasses = computed(() => {
  const baseClasses = [
    'inline-flex',
    'items-center',
    'justify-center',
    'font-medium',
    'rounded-lg',
    'transition-all',
    'duration-200',
    'focus:outline-none',
    'focus:ring-2',
    'focus:ring-offset-2',
    'disabled:opacity-50',
    'disabled:cursor-not-allowed',
    'transform',
    'active:scale-95'
  ]

  // 尺寸类
  const sizeClasses = {
    sm: 'px-3 py-1.5 text-sm',
    md: 'px-4 py-2 text-base',
    lg: 'px-6 py-3 text-lg'
  }

  // 变体类
  const variantClasses = {
    primary: [
      'bg-gradient-to-r',
      'from-blue-500',
      'to-blue-600',
      'text-white',
      'hover:from-blue-600',
      'hover:to-blue-700',
      'hover:shadow-lg',
      'focus:ring-blue-500',
      'dark:from-blue-600',
      'dark:to-blue-700'
    ],
    secondary: [
      'bg-gray-500',
      'text-white',
      'hover:bg-gray-600',
      'hover:shadow-lg',
      'focus:ring-gray-500',
      'dark:bg-gray-600',
      'dark:hover:bg-gray-700'
    ],
    success: [
      'bg-gradient-to-r',
      'from-green-500',
      'to-green-600',
      'text-white',
      'hover:from-green-600',
      'hover:to-green-700',
      'hover:shadow-lg',
      'focus:ring-green-500'
    ],
    danger: [
      'bg-gradient-to-r',
      'from-red-500',
      'to-red-600',
      'text-white',
      'hover:from-red-600',
      'hover:to-red-700',
      'hover:shadow-lg',
      'focus:ring-red-500'
    ],
    warning: [
      'bg-gradient-to-r',
      'from-yellow-500',
      'to-yellow-600',
      'text-white',
      'hover:from-yellow-600',
      'hover:to-yellow-700',
      'hover:shadow-lg',
      'focus:ring-yellow-500'
    ],
    ghost: [
      'text-gray-700',
      'hover:bg-gray-100',
      'focus:ring-gray-300',
      'dark:text-gray-200',
      'dark:hover:bg-gray-700'
    ],
    outline: [
      'border-2',
      'border-blue-500',
      'text-blue-500',
      'hover:bg-blue-50',
      'hover:border-blue-600',
      'hover:text-blue-600',
      'focus:ring-blue-500',
      'dark:border-blue-400',
      'dark:text-blue-400',
      'dark:hover:bg-blue-900/20'
    ]
  }

  const widthClass = props.fullWidth ? 'w-full' : ''

  return [
    ...baseClasses,
    sizeClasses[props.size],
    ...variantClasses[props.variant],
    widthClass
  ].filter(Boolean).join(' ')
})

const handleClick = (event: MouseEvent) => {
  if (!props.disabled && !props.loading) {
    emit('click', event)
  }
}
</script>
