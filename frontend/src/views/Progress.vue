<template>
  <div class="min-h-screen bg-gray-50">
    <div class="container mx-auto px-4 py-8 max-w-6xl">
      <h1 class="text-4xl font-bold text-gray-900 mb-2">学习进度</h1>
      <p class="text-gray-600 mb-8">查看你的学习数据和进步轨迹</p>

      <!-- 概览卡片 -->
      <div class="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
        <div class="bg-gradient-to-br from-blue-500 to-blue-600 rounded-lg shadow-lg p-6 text-white">
          <div class="text-sm opacity-90 mb-2">总练习次数</div>
          <div class="text-4xl font-bold mb-1">{{ overview.total_practices }}</div>
          <div class="text-sm opacity-75">最近7天: {{ overview.recent_practices }} 次</div>
        </div>
        <div class="bg-gradient-to-br from-green-500 to-green-600 rounded-lg shadow-lg p-6 text-white">
          <div class="text-sm opacity-90 mb-2">总题目数</div>
          <div class="text-4xl font-bold mb-1">{{ overview.total_questions }}</div>
          <div class="text-sm opacity-75">正确: {{ overview.total_correct }} 题</div>
        </div>
        <div class="bg-gradient-to-br from-purple-500 to-purple-600 rounded-lg shadow-lg p-6 text-white">
          <div class="text-sm opacity-90 mb-2">平均准确率</div>
          <div class="text-4xl font-bold mb-1">{{ overview.avg_accuracy }}%</div>
          <div class="text-sm opacity-75">总用时: {{ overview.total_time_minutes }} 分钟</div>
        </div>
      </div>

      <!-- 学习趋势图表 -->
      <div class="bg-white rounded-lg shadow-md p-6 mb-8">
        <h2 class="text-xl font-bold text-gray-900 mb-4">学习趋势 (最近7天)</h2>
        <div class="h-64 flex items-end justify-between gap-2">
          <div
            v-for="item in trendData"
            :key="item.date"
            class="flex-1 flex flex-col items-center"
          >
            <div class="w-full bg-blue-100 rounded-t relative group cursor-pointer hover:bg-blue-200 transition-colors"
                 :style="{ height: getBarHeight(item.practice_count) + 'px' }">
              <div class="absolute -top-8 left-1/2 transform -translate-x-1/2 bg-gray-800 text-white text-xs rounded px-2 py-1 opacity-0 group-hover:opacity-100 transition-opacity whitespace-nowrap">
                {{ item.practice_count }}次 / {{ item.accuracy }}%
              </div>
            </div>
            <div class="text-xs text-gray-600 mt-2">{{ formatDate(item.date) }}</div>
          </div>
        </div>
      </div>

      <!-- 最近练习记录 -->
      <div class="bg-white rounded-lg shadow-md p-6">
        <h2 class="text-xl font-bold text-gray-900 mb-4">最近练习记录</h2>
        <div class="space-y-3">
          <div
            v-for="practice in recentPractices"
            :key="practice.id"
            class="flex items-center justify-between p-4 bg-gray-50 rounded-lg hover:bg-gray-100 transition-colors"
          >
            <div class="flex items-center gap-4">
              <div class="w-12 h-12 rounded-full flex items-center justify-center"
                   :class="practice.accuracy >= 80 ? 'bg-green-100 text-green-600' : practice.accuracy >= 60 ? 'bg-yellow-100 text-yellow-600' : 'bg-red-100 text-red-600'">
                <span class="text-lg font-bold">{{ practice.accuracy }}%</span>
              </div>
              <div>
                <div class="font-medium text-gray-900">
                  {{ practice.total_questions }} 题 · 正确 {{ practice.correct_count }} 题
                </div>
                <div class="text-sm text-gray-500">
                  {{ formatDateTime(practice.created_at) }} · 用时 {{ formatTime(practice.time_spent) }}
                </div>
              </div>
            </div>
            <div class="flex items-center gap-2">
              <span class="px-3 py-1 rounded-full text-xs font-medium"
                    :class="practice.score >= 90 ? 'bg-green-100 text-green-700' : practice.score >= 70 ? 'bg-blue-100 text-blue-700' : 'bg-gray-100 text-gray-700'">
                {{ practice.score }} 分
              </span>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { getProgressOverview, getProgressTrend, getRecentPractices } from '../api/progress'

// 数据
const overview = ref({
  total_practices: 0,
  total_questions: 0,
  total_correct: 0,
  avg_accuracy: 0,
  total_time_minutes: 0,
  recent_practices: 0
})

const trendData = ref<any[]>([])
const recentPractices = ref<any[]>([])

// 加载概览数据
const loadOverview = async () => {
  try {
    const res = await getProgressOverview()
    if (res.data.code === 200) {
      overview.value = res.data.data
    }
  } catch (error) {
    console.error('加载概览失败:', error)
  }
}

// 加载趋势数据
const loadTrend = async () => {
  try {
    const res = await getProgressTrend(7)
    if (res.data.code === 200) {
      trendData.value = res.data.data.trend
    }
  } catch (error) {
    console.error('加载趋势失败:', error)
  }
}

// 加载最近练习
const loadRecent = async () => {
  try {
    const res = await getRecentPractices(10)
    if (res.data.code === 200) {
      recentPractices.value = res.data.data.practices
    }
  } catch (error) {
    console.error('加载最近练习失败:', error)
  }
}

// 计算柱状图高度
const getBarHeight = (count: number) => {
  const maxCount = Math.max(...trendData.value.map(item => item.practice_count), 1)
  return Math.max((count / maxCount) * 200, 10)
}

// 格式化日期
const formatDate = (dateStr: string) => {
  const date = new Date(dateStr)
  return `${date.getMonth() + 1}/${date.getDate()}`
}

const formatDateTime = (dateStr: string) => {
  const date = new Date(dateStr)
  return date.toLocaleString('zh-CN', {
    month: '2-digit',
    day: '2-digit',
    hour: '2-digit',
    minute: '2-digit'
  })
}

const formatTime = (seconds: number) => {
  const minutes = Math.floor(seconds / 60)
  const secs = seconds % 60
  return `${minutes}分${secs}秒`
}

// 初始化
onMounted(() => {
  loadOverview()
  loadTrend()
  loadRecent()
})
</script>