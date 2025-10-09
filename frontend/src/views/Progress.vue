<template>
  <div class="min-h-screen bg-gray-50">
    <div class="container mx-auto px-4 py-8 max-w-6xl">
      <div class="flex items-center justify-between mb-8">
        <div>
          <h1 class="text-4xl font-bold text-gray-900 mb-2">学习进度</h1>
          <p class="text-gray-600">查看你的学习数据和进步轨迹</p>
        </div>
        <div class="flex gap-3">
          <button
            @click="generateReport('week')"
            :disabled="isGenerating"
            class="px-6 py-3 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition-colors disabled:bg-gray-400 disabled:cursor-not-allowed flex items-center gap-2"
          >
            <svg v-if="isGenerating" class="animate-spin h-5 w-5 text-white" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
              <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
              <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
            </svg>
            <span v-if="isGenerating">AI分析中 (约20秒)...</span>
            <span v-else>生成周报告</span>
          </button>
          <button
            @click="generateReport('month')"
            :disabled="isGenerating"
            class="px-6 py-3 bg-purple-600 text-white rounded-lg hover:bg-purple-700 transition-colors disabled:bg-gray-400 disabled:cursor-not-allowed flex items-center gap-2"
          >
            <svg v-if="isGenerating" class="animate-spin h-5 w-5 text-white" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
              <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
              <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
            </svg>
            <span v-if="isGenerating">AI分析中 (约20秒)...</span>
            <span v-else>生成月报告</span>
          </button>
        </div>
      </div>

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
      <div class="bg-white rounded-lg shadow-md p-6 mb-8">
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

      <!-- 学习报告列表 -->
      <div class="bg-white rounded-lg shadow-md p-6" v-if="reports.length > 0">
        <h2 class="text-xl font-bold text-gray-900 mb-4">学习报告</h2>
        <div class="space-y-3">
          <div
            v-for="report in reports"
            :key="report.id"
            @click="viewReport(report)"
            class="p-4 bg-gray-50 rounded-lg hover:bg-gray-100 transition-colors cursor-pointer"
          >
            <div class="flex items-center justify-between">
              <div class="flex-1">
                <div class="flex items-center gap-3 mb-2">
                  <span class="px-3 py-1 rounded-full text-xs font-medium"
                        :class="report.period === 'week' ? 'bg-blue-100 text-blue-700' : 'bg-purple-100 text-purple-700'">
                    {{ report.period === 'week' ? '周报告' : '月报告' }}
                  </span>
                  <span class="text-sm text-gray-600">
                    {{ formatDate(report.start_date) }} - {{ formatDate(report.end_date) }}
                  </span>
                </div>
                <div class="flex items-center gap-6 text-sm text-gray-600">
                  <span>练习 {{ report.total_practices }} 次</span>
                  <span>题目 {{ report.total_questions }} 题</span>
                  <span>准确率 {{ report.accuracy }}%</span>
                </div>
              </div>
              <div class="text-sm text-gray-500">
                {{ formatDateTime(report.created_at) }}
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- 报告详情弹窗 -->
    <div v-if="showReportModal" class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50 p-4" @click.self="closeReportModal">
      <div class="bg-white rounded-lg shadow-xl max-w-4xl w-full max-h-[90vh] overflow-hidden">
        <div class="flex items-center justify-between p-6 border-b">
          <h2 class="text-2xl font-bold text-gray-900">学习报告</h2>
          <button @click="closeReportModal" class="text-gray-500 hover:text-gray-700">
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
            </svg>
          </button>
        </div>
        <div class="p-6 overflow-y-auto max-h-[calc(90vh-140px)]">
          <div v-if="currentReport" class="prose max-w-none">
            <div v-html="renderMarkdown(currentReport.report_content)"></div>
          </div>
        </div>
        <div class="flex items-center justify-end gap-3 p-6 border-t">
          <button @click="exportReport" class="px-6 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition-colors">
            导出PDF
          </button>
          <button @click="closeReportModal" class="px-6 py-2 bg-gray-200 text-gray-700 rounded-lg hover:bg-gray-300 transition-colors">
            关闭
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { getProgressOverview, getProgressTrend, getRecentPractices } from '../api/progress'
import { generateLearningReport, getLearningReports } from '../api/learningReport'
import { marked } from 'marked'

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
const reports = ref<any[]>([])
const isGenerating = ref(false)
const showReportModal = ref(false)
const currentReport = ref<any>(null)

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

// 加载报告列表
const loadReports = async () => {
  try {
    const res = await getLearningReports(5)
    if (res.data.code === 200) {
      reports.value = res.data.data.reports
    }
  } catch (error) {
    console.error('加载报告列表失败:', error)
  }
}

// 生成报告
const generateReport = async (period: 'week' | 'month') => {
  if (isGenerating.value) return

  isGenerating.value = true

  // 显示友好的提示信息
  const periodName = period === 'week' ? '周' : '月'
  console.log(`开始生成${periodName}报告，AI分析需要约20-30秒，请耐心等待...`)

  try {
    const res = await generateLearningReport(period)
    if (res.data.code === 200) {
      alert(`${periodName}报告生成成功！`)
      // 重新加载报告列表
      await loadReports()
      // 自动打开新生成的报告
      currentReport.value = res.data.data
      showReportModal.value = true
    } else {
      alert(res.data.message || '报告生成失败')
    }
  } catch (error: any) {
    console.error('生成报告失败:', error)

    // 更详细的错误处理
    let errorMessage = '报告生成失败，请稍后重试'

    if (error.code === 'ECONNABORTED' || error.message?.includes('timeout')) {
      errorMessage = 'AI服务响应超时，请检查网络连接或稍后重试'
    } else if (error.response?.status === 400) {
      errorMessage = error.response?.data?.detail || '该时间段内没有练习记录，无法生成报告'
    } else if (error.response?.status === 500) {
      errorMessage = 'AI服务暂时不可用，请稍后重试'
    } else if (error.response?.data?.detail) {
      errorMessage = error.response.data.detail
    }

    alert(errorMessage)
  } finally {
    isGenerating.value = false
  }
}

// 查看报告
const viewReport = (report: any) => {
  currentReport.value = report
  showReportModal.value = true
}

// 关闭报告弹窗
const closeReportModal = () => {
  showReportModal.value = false
  currentReport.value = null
}

// 渲染Markdown
const renderMarkdown = (content: string) => {
  return marked(content)
}

// 导出报告
const exportReport = () => {
  if (!currentReport.value) return

  // 创建一个新窗口打印
  const printWindow = window.open('', '_blank')
  if (printWindow) {
    printWindow.document.write(`
      <!DOCTYPE html>
      <html>
      <head>
        <title>学习报告</title>
        <style>
          body { font-family: Arial, sans-serif; padding: 20px; line-height: 1.6; }
          h1 { color: #333; border-bottom: 2px solid #333; padding-bottom: 10px; }
          h2 { color: #555; margin-top: 20px; }
          ul { padding-left: 20px; }
          li { margin: 5px 0; }
        </style>
      </head>
      <body>
        ${renderMarkdown(currentReport.value.report_content)}
      </body>
      </html>
    `)
    printWindow.document.close()
    printWindow.print()
  }
}

// 初始化
onMounted(() => {
  loadOverview()
  loadTrend()
  loadRecent()
  loadReports()
})
</script>

<style scoped>
.prose {
  color: #374151;
}

.prose h1 {
  font-size: 1.875rem;
  font-weight: 700;
  margin-bottom: 1rem;
  color: #111827;
}

.prose h2 {
  font-size: 1.5rem;
  font-weight: 600;
  margin-top: 1.5rem;
  margin-bottom: 0.75rem;
  color: #1f2937;
}

.prose p {
  margin-bottom: 1rem;
}

.prose ul {
  list-style-type: disc;
  padding-left: 1.5rem;
  margin-bottom: 1rem;
}

.prose li {
  margin-bottom: 0.5rem;
}
</style>