<template>
  <div class="animate-pulse">
    <!-- 卡片骨架 -->
    <div v-if="type === 'card'" class="bg-white dark:bg-gray-800 rounded-xl shadow-sm p-6 space-y-4">
      <div class="h-6 bg-gray-200 dark:bg-gray-700 rounded w-3/4"></div>
      <div class="h-4 bg-gray-200 dark:bg-gray-700 rounded w-full"></div>
      <div class="h-4 bg-gray-200 dark:bg-gray-700 rounded w-5/6"></div>
      <div class="flex gap-3 mt-4">
        <div class="h-4 bg-gray-200 dark:bg-gray-700 rounded w-20"></div>
        <div class="h-4 bg-gray-200 dark:bg-gray-700 rounded w-20"></div>
        <div class="h-4 bg-gray-200 dark:bg-gray-700 rounded w-24"></div>
      </div>
    </div>

    <!-- 统计卡片骨架 -->
    <div v-else-if="type === 'stats'" class="bg-gradient-to-br from-gray-200 to-gray-300 dark:from-gray-700 dark:to-gray-800 rounded-xl p-6">
      <div class="flex items-center justify-between">
        <div class="space-y-2 flex-1">
          <div class="h-3 bg-gray-300 dark:bg-gray-600 rounded w-20"></div>
          <div class="h-8 bg-gray-300 dark:bg-gray-600 rounded w-16"></div>
        </div>
        <div class="w-12 h-12 bg-gray-300 dark:bg-gray-600 rounded-lg"></div>
      </div>
    </div>

    <!-- 列表项骨架 -->
    <div v-else-if="type === 'list-item'" class="bg-white dark:bg-gray-800 rounded-xl shadow-sm p-6 space-y-3">
      <div class="flex items-center gap-3">
        <div class="h-6 bg-gray-200 dark:bg-gray-700 rounded w-1/2"></div>
        <div class="h-5 bg-gray-200 dark:bg-gray-700 rounded-full w-16"></div>
      </div>
      <div class="h-4 bg-gray-200 dark:bg-gray-700 rounded w-full"></div>
      <div class="flex gap-4">
        <div class="h-4 bg-gray-200 dark:bg-gray-700 rounded w-24"></div>
        <div class="h-4 bg-gray-200 dark:bg-gray-700 rounded w-20"></div>
        <div class="h-4 bg-gray-200 dark:bg-gray-700 rounded w-32"></div>
      </div>
    </div>

    <!-- 详情页骨架 -->
    <div v-else-if="type === 'detail'" class="space-y-6">
      <!-- 标题区域 -->
      <div class="flex items-center gap-4">
        <div class="h-8 bg-gray-200 dark:bg-gray-700 rounded w-1/3"></div>
        <div class="h-6 bg-gray-200 dark:bg-gray-700 rounded-full w-20"></div>
      </div>

      <!-- 信息卡片 -->
      <div class="bg-white dark:bg-gray-800 rounded-xl shadow-sm p-6 space-y-4">
        <div class="h-5 bg-gray-200 dark:bg-gray-700 rounded w-32"></div>
        <div class="grid grid-cols-4 gap-4">
          <div class="space-y-2">
            <div class="h-3 bg-gray-200 dark:bg-gray-700 rounded w-16"></div>
            <div class="h-6 bg-gray-200 dark:bg-gray-700 rounded w-20"></div>
          </div>
          <div class="space-y-2">
            <div class="h-3 bg-gray-200 dark:bg-gray-700 rounded w-16"></div>
            <div class="h-6 bg-gray-200 dark:bg-gray-700 rounded w-20"></div>
          </div>
          <div class="space-y-2">
            <div class="h-3 bg-gray-200 dark:bg-gray-700 rounded w-16"></div>
            <div class="h-6 bg-gray-200 dark:bg-gray-700 rounded w-20"></div>
          </div>
          <div class="space-y-2">
            <div class="h-3 bg-gray-200 dark:bg-gray-700 rounded w-16"></div>
            <div class="h-6 bg-gray-200 dark:bg-gray-700 rounded w-20"></div>
          </div>
        </div>
      </div>

      <!-- 内容区域 -->
      <div class="bg-white dark:bg-gray-800 rounded-xl shadow-sm p-6 space-y-6">
        <div class="h-5 bg-gray-200 dark:bg-gray-700 rounded w-32"></div>
        <div v-for="i in 3" :key="i" class="p-4 border border-gray-200 dark:border-gray-700 rounded-lg space-y-3">
          <div class="h-4 bg-gray-200 dark:bg-gray-700 rounded w-full"></div>
          <div class="h-4 bg-gray-200 dark:bg-gray-700 rounded w-5/6"></div>
          <div class="h-16 bg-gray-100 dark:bg-gray-900 rounded-lg"></div>
        </div>
      </div>
    </div>

    <!-- 表单骨架 -->
    <div v-else-if="type === 'form'" class="bg-white dark:bg-gray-800 rounded-xl shadow-sm p-8 space-y-6">
      <div v-for="i in count" :key="i" class="space-y-2">
        <div class="h-4 bg-gray-200 dark:bg-gray-700 rounded w-24"></div>
        <div class="h-10 bg-gray-200 dark:bg-gray-700 rounded w-full"></div>
      </div>
      <div class="flex gap-4">
        <div class="h-10 bg-gray-200 dark:bg-gray-700 rounded flex-1"></div>
        <div class="h-10 bg-gray-200 dark:bg-gray-700 rounded w-24"></div>
      </div>
    </div>

    <!-- 默认骨架 -->
    <div v-else class="space-y-3">
      <div class="h-4 bg-gray-200 dark:bg-gray-700 rounded w-full"></div>
      <div class="h-4 bg-gray-200 dark:bg-gray-700 rounded w-5/6"></div>
      <div class="h-4 bg-gray-200 dark:bg-gray-700 rounded w-4/6"></div>
    </div>
  </div>
</template>

<script setup lang="ts">
interface Props {
  type?: 'card' | 'stats' | 'list-item' | 'detail' | 'form' | 'default'
  count?: number
}

withDefaults(defineProps<Props>(), {
  type: 'default',
  count: 3
})
</script>
