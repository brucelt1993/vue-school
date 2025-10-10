<template>
  <div class="container mx-auto px-4 py-8 max-w-6xl">
    <!-- 加载状态 -->
    <div v-if="isLoading">
      <SkeletonLoader type="detail" />
    </div>

    <!-- 试卷内容 -->
    <div v-else-if="paper" class="space-y-6">
      <!-- 页头 -->
      <div class="flex items-start justify-between">
        <div class="flex-1">
          <div class="flex items-center gap-3 mb-2">
            <button
              @click="$router.push('/teacher')"
              class="text-gray-500 hover:text-gray-700 dark:text-gray-400 dark:hover:text-gray-200 transition"
            >
              <ArrowLeft :size="24" />
            </button>
            <h1 class="text-3xl font-bold text-gray-800">{{ paper.title }}</h1>
            <span
              class="px-3 py-1 text-sm rounded-full"
              :class="{
                'bg-green-100 text-green-600': paper.status === 'published',
                'bg-yellow-100 text-yellow-600': paper.status === 'draft',
                'bg-gray-100 text-gray-600': paper.status === 'archived'
              }"
            >
              {{ getStatusText(paper.status) }}
            </span>
          </div>
          <p v-if="paper.description" class="text-gray-600 mt-2">{{ paper.description }}</p>
        </div>
        <div class="flex gap-2">
          <button
            v-if="paper.status === 'draft'"
            @click="publishPaper"
            class="px-4 py-2 bg-green-500 text-white rounded-lg hover:bg-green-600 transition inline-flex items-center gap-2"
          >
            <Send :size="18" />
            <span>发布试卷</span>
          </button>
          <button
            @click="exportPdf"
            :disabled="isExporting"
            class="px-4 py-2 bg-gray-500 text-white rounded-lg hover:bg-gray-600 transition disabled:opacity-50 inline-flex items-center gap-2"
          >
            <Download :size="18" />
            <span>{{ isExporting ? '导出中...' : '导出PDF' }}</span>
          </button>
        </div>
      </div>

      <!-- 试卷信息卡片 -->
      <div class="bg-white rounded-xl shadow-sm p-6">
        <h2 class="text-lg font-semibold text-gray-800 mb-4">📋 试卷信息</h2>
        <div class="grid grid-cols-2 md:grid-cols-4 gap-4">
          <div>
            <p class="text-sm text-gray-500">年级</p>
            <p class="text-lg font-semibold text-gray-800">{{ paper.grade }}</p>
          </div>
          <div>
            <p class="text-sm text-gray-500">题目数量</p>
            <p class="text-lg font-semibold text-gray-800">{{ paper.total_questions }} 题</p>
          </div>
          <div>
            <p class="text-sm text-gray-500">总分</p>
            <p class="text-lg font-semibold text-gray-800">{{ paper.total_score }} 分</p>
          </div>
          <div>
            <p class="text-sm text-gray-500">整体难度</p>
            <p class="text-lg font-semibold text-gray-800">{{ getDifficultyText(paper.difficulty) }}</p>
          </div>
        </div>
        <div class="mt-4 pt-4 border-t">
          <p class="text-sm text-gray-500 mb-2">知识点</p>
          <p class="text-gray-800">{{ paper.knowledge_points }}</p>
        </div>
        <div v-if="paper.difficulty_distribution" class="mt-4 pt-4 border-t">
          <p class="text-sm text-gray-500 mb-2">难度分布</p>
          <div class="flex gap-4">
            <div class="flex items-center gap-2">
              <span class="text-sm text-gray-600">简单:</span>
              <span class="text-sm font-semibold text-green-600">{{ paper.difficulty_distribution.easy }}%</span>
            </div>
            <div class="flex items-center gap-2">
              <span class="text-sm text-gray-600">中等:</span>
              <span class="text-sm font-semibold text-yellow-600">{{ paper.difficulty_distribution.medium }}%</span>
            </div>
            <div class="flex items-center gap-2">
              <span class="text-sm text-gray-600">困难:</span>
              <span class="text-sm font-semibold text-red-600">{{ paper.difficulty_distribution.hard }}%</span>
            </div>
          </div>
        </div>
      </div>

      <!-- 题目列表 -->
      <div class="bg-white rounded-xl shadow-sm p-6">
        <h2 class="text-lg font-semibold text-gray-800 mb-4">📝 试卷题目</h2>
        <div class="space-y-6">
          <div
            v-for="question in paper.questions"
            :key="question.id"
            class="p-4 border border-gray-200 rounded-lg hover:border-blue-300 transition"
          >
            <!-- 题目头部 -->
            <div class="flex items-start justify-between mb-3">
              <div class="flex items-center gap-3">
                <span class="text-lg font-bold text-blue-600">{{ question.question_number }}.</span>
                <span
                  class="px-2 py-1 text-xs rounded"
                  :class="{
                    'bg-green-100 text-green-600': question.difficulty === 'easy',
                    'bg-yellow-100 text-yellow-600': question.difficulty === 'medium',
                    'bg-red-100 text-red-600': question.difficulty === 'hard'
                  }"
                >
                  {{ getDifficultyText(question.difficulty) }}
                </span>
                <span class="text-sm text-gray-500">{{ question.question_type }}</span>
              </div>
              <span class="text-sm font-semibold text-gray-700">{{ question.score }} 分</span>
            </div>

            <!-- 题目内容 -->
            <div class="mb-3">
              <p class="text-gray-800 text-lg">{{ question.question_content }}</p>
            </div>

            <!-- 答案 -->
            <div class="bg-blue-50 rounded-lg p-3 mb-2">
              <p class="text-sm text-gray-600 mb-1">✓ 答案：</p>
              <p class="text-gray-800 font-medium">{{ question.answer }}</p>
            </div>

            <!-- 解析 -->
            <div v-if="question.explanation" class="bg-gray-50 rounded-lg p-3">
              <p class="text-sm text-gray-600 mb-1">💡 解析：</p>
              <p class="text-gray-700">{{ question.explanation }}</p>
            </div>
          </div>
        </div>
      </div>

      <!-- 底部操作栏 -->
      <div class="flex justify-between items-center bg-white dark:bg-gray-800 rounded-xl shadow-sm p-6">
        <button
          @click="$router.push('/teacher')"
          class="px-6 py-2 text-gray-700 dark:text-gray-200 hover:bg-gray-100 dark:hover:bg-gray-700 rounded-lg transition inline-flex items-center gap-2"
        >
          <ArrowLeft :size="18" />
          <span>返回列表</span>
        </button>
        <div class="flex gap-3">
          <button
            v-if="paper.status === 'draft'"
            @click="publishPaper"
            class="px-6 py-2 bg-green-500 text-white rounded-lg hover:bg-green-600 transition inline-flex items-center gap-2"
          >
            <Send :size="18" />
            <span>发布试卷</span>
          </button>
          <button
            @click="exportPdf"
            :disabled="isExporting"
            class="px-6 py-2 bg-blue-500 text-white rounded-lg hover:bg-blue-600 transition disabled:opacity-50 inline-flex items-center gap-2"
          >
            <Download :size="18" />
            <span>{{ isExporting ? '导出中...' : '导出PDF' }}</span>
          </button>
          <button
            @click="deletePaperConfirm"
            class="px-6 py-2 bg-red-500 text-white rounded-lg hover:bg-red-600 transition inline-flex items-center gap-2"
          >
            <Trash2 :size="18" />
            <span>删除试卷</span>
          </button>
        </div>
      </div>
    </div>

    <!-- 错误状态 -->
    <div v-else class="text-center py-12">
      <svg class="mx-auto h-16 w-16 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
      </svg>
      <p class="mt-4 text-gray-600">试卷不存在或加载失败</p>
      <button
        @click="$router.push('/teacher')"
        class="mt-4 text-blue-500 hover:text-blue-600"
      >
        返回列表
      </button>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { getPaperDetail, updatePaperStatus, deletePaper, exportPaperPdf, type TeacherPaperDetail } from '@/api/teacher'
import { useToast } from '@/composables/useToast'
import { ArrowLeft, Send, Download, Trash2 } from 'lucide-vue-next'
import SkeletonLoader from '@/components/SkeletonLoader.vue'

const router = useRouter()
const route = useRoute()
const toast = useToast()

const paper = ref<TeacherPaperDetail | null>(null)
const isLoading = ref(false)
const isExporting = ref(false)

// 加载试卷详情
const loadPaper = async () => {
  try {
    isLoading.value = true
    const paperId = Number(route.params.id)
    const response = await getPaperDetail(paperId)
    paper.value = response.data
  } catch (error: any) {
    toast.error(error.response?.data?.detail || '加载失败')
  } finally {
    isLoading.value = false
  }
}

// 发布试卷
const publishPaper = async () => {
  if (!paper.value) return
  try {
    await updatePaperStatus(paper.value.id, 'published')
    toast.success('发布成功')
    await loadPaper()
  } catch (error: any) {
    toast.error(error.response?.data?.detail || '发布失败')
  }
}

// 删除试卷
const deletePaperConfirm = async () => {
  if (!paper.value) return
  if (confirm('确定要删除这份试卷吗？')) {
    try {
      await deletePaper(paper.value.id)
      toast.success('删除成功')
      router.push('/teacher')
    } catch (error: any) {
      toast.error(error.response?.data?.detail || '删除失败')
    }
  }
}

// 导出PDF
const exportPdf = async () => {
  if (!paper.value) return
  try {
    isExporting.value = true
    const response = await exportPaperPdf(paper.value.id)

    // 创建Blob对象
    const blob = new Blob([response.data], { type: 'application/pdf' })

    // 创建下载链接
    const url = window.URL.createObjectURL(blob)
    const link = document.createElement('a')
    link.href = url
    link.download = `${paper.value.title}.pdf`

    // 触发下载
    document.body.appendChild(link)
    link.click()

    // 清理
    document.body.removeChild(link)
    window.URL.revokeObjectURL(url)

    toast.success('PDF导出成功')
  } catch (error: any) {
    toast.error(error.response?.data?.detail || '导出失败')
  } finally {
    isExporting.value = false
  }
}

// 获取状态文本
const getStatusText = (status: string) => {
  const map: Record<string, string> = {
    draft: '草稿',
    published: '已发布',
    archived: '已归档'
  }
  return map[status] || status
}

// 获取难度文本
const getDifficultyText = (difficulty: string) => {
  const map: Record<string, string> = {
    easy: '简单',
    medium: '中等',
    hard: '困难'
  }
  return map[difficulty] || difficulty
}

onMounted(() => {
  loadPaper()
})
</script>
