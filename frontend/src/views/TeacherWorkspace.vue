<template>
  <div class="container mx-auto px-4 py-8">
    <!-- 页头 -->
    <div class="flex items-center justify-between mb-8">
      <div>
        <h1 class="text-3xl font-bold text-gray-800">🎓 教师工作台</h1>
        <p class="text-gray-600 mt-2">AI智能出题，轻松创建试卷</p>
      </div>
      <button
        @click="goToGenerate"
        class="px-6 py-3 bg-gradient-to-r from-blue-500 to-purple-500 text-white font-semibold rounded-lg hover:from-blue-600 hover:to-purple-600 transition flex items-center gap-2"
      >
        <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4" />
        </svg>
        <span>AI生成试卷</span>
      </button>
    </div>

    <!-- 统计卡片 -->
    <div class="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
      <div class="bg-gradient-to-br from-blue-500 to-blue-600 rounded-xl p-6 text-white">
        <div class="flex items-center justify-between">
          <div>
            <p class="text-blue-100 text-sm">全部试卷</p>
            <p class="text-3xl font-bold mt-1">{{ totalPapers }}</p>
          </div>
          <div class="w-12 h-12 bg-white bg-opacity-20 rounded-lg flex items-center justify-center">
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
            </svg>
          </div>
        </div>
      </div>

      <div class="bg-gradient-to-br from-green-500 to-green-600 rounded-xl p-6 text-white">
        <div class="flex items-center justify-between">
          <div>
            <p class="text-green-100 text-sm">已发布</p>
            <p class="text-3xl font-bold mt-1">{{ publishedCount }}</p>
          </div>
          <div class="w-12 h-12 bg-white bg-opacity-20 rounded-lg flex items-center justify-center">
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7" />
            </svg>
          </div>
        </div>
      </div>

      <div class="bg-gradient-to-br from-yellow-500 to-yellow-600 rounded-xl p-6 text-white">
        <div class="flex items-center justify-between">
          <div>
            <p class="text-yellow-100 text-sm">草稿</p>
            <p class="text-3xl font-bold mt-1">{{ draftCount }}</p>
          </div>
          <div class="w-12 h-12 bg-white bg-opacity-20 rounded-lg flex items-center justify-center">
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z" />
            </svg>
          </div>
        </div>
      </div>

      <div class="bg-gradient-to-br from-gray-500 to-gray-600 rounded-xl p-6 text-white">
        <div class="flex items-center justify-between">
          <div>
            <p class="text-gray-100 text-sm">已归档</p>
            <p class="text-3xl font-bold mt-1">{{ archivedCount }}</p>
          </div>
          <div class="w-12 h-12 bg-white bg-opacity-20 rounded-lg flex items-center justify-center">
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 8h14M5 8a2 2 0 110-4h14a2 2 0 110 4M5 8v10a2 2 0 002 2h10a2 2 0 002-2V8m-9 4h4" />
            </svg>
          </div>
        </div>
      </div>
    </div>

    <!-- 筛选和搜索 -->
    <div class="bg-white rounded-xl shadow-sm p-6 mb-6">
      <div class="flex gap-4">
        <button
          v-for="filter in filters"
          :key="filter.value"
          @click="currentFilter = filter.value; loadPapers()"
          class="px-4 py-2 rounded-lg transition"
          :class="currentFilter === filter.value
            ? 'bg-blue-500 text-white'
            : 'bg-gray-100 text-gray-700 hover:bg-gray-200'"
        >
          {{ filter.label }}
        </button>
      </div>
    </div>

    <!-- 试卷列表 -->
    <div v-if="isLoading" class="text-center py-12">
      <svg class="animate-spin h-12 w-12 mx-auto text-blue-500" fill="none" viewBox="0 0 24 24">
        <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
        <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
      </svg>
      <p class="mt-4 text-gray-600">加载中...</p>
    </div>

    <div v-else-if="papers.length === 0" class="bg-white rounded-xl shadow-sm p-12 text-center">
      <svg class="mx-auto h-16 w-16 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
      </svg>
      <p class="mt-4 text-gray-600">暂无试卷</p>
      <button
        @click="goToGenerate"
        class="mt-4 text-blue-500 hover:text-blue-600"
      >
        立即创建
      </button>
    </div>

    <div v-else class="space-y-4">
      <div
        v-for="paper in papers"
        :key="paper.id"
        class="bg-white rounded-xl shadow-sm p-6 hover:shadow-md transition cursor-pointer"
        @click="viewDetail(paper.id)"
      >
        <div class="flex items-start justify-between">
          <div class="flex-1">
            <div class="flex items-center gap-3 mb-2">
              <h3 class="text-lg font-semibold text-gray-800">{{ paper.title }}</h3>
              <span
                class="px-2 py-1 text-xs rounded-full"
                :class="{
                  'bg-green-100 text-green-600': paper.status === 'published',
                  'bg-yellow-100 text-yellow-600': paper.status === 'draft',
                  'bg-gray-100 text-gray-600': paper.status === 'archived'
                }"
              >
                {{ getStatusText(paper.status) }}
              </span>
            </div>
            <p v-if="paper.description" class="text-gray-600 text-sm mb-3">{{ paper.description }}</p>
            <div class="flex flex-wrap gap-3 text-sm text-gray-500">
              <span class="flex items-center gap-1">
                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 7h.01M7 3h5c.512 0 1.024.195 1.414.586l7 7a2 2 0 010 2.828l-7 7a2 2 0 01-2.828 0l-7-7A1.994 1.994 0 013 12V7a4 4 0 014-4z" />
                </svg>
                {{ paper.grade }}
              </span>
              <span class="flex items-center gap-1">
                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
                </svg>
                {{ paper.total_questions }}题
              </span>
              <span class="flex items-center gap-1">
                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
                </svg>
                {{ formatDate(paper.created_at) }}
              </span>
            </div>
          </div>
          <div class="flex gap-2">
            <button
              v-if="paper.status === 'draft'"
              @click.stop="publishPaper(paper.id)"
              class="px-3 py-2 text-sm bg-green-500 text-white rounded-lg hover:bg-green-600 transition"
            >
              发布
            </button>
            <button
              @click.stop="deletePaperConfirm(paper.id)"
              class="px-3 py-2 text-sm bg-red-500 text-white rounded-lg hover:bg-red-600 transition"
            >
              删除
            </button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, computed } from 'vue'
import { useRouter } from 'vue-router'
import { getPaperList, deletePaper, updatePaperStatus, type TeacherPaper } from '@/api/teacher'
import { useToast } from '@/composables/useToast'

const toast = useToast()
const router = useRouter()

const papers = ref<TeacherPaper[]>([])
const isLoading = ref(false)
const currentFilter = ref<string | null>(null)

const filters = [
  { label: '全部', value: null },
  { label: '草稿', value: 'draft' },
  { label: '已发布', value: 'published' },
  { label: '已归档', value: 'archived' }
]

// 统计
const totalPapers = computed(() => papers.value.length)
const publishedCount = computed(() => papers.value.filter(p => p.status === 'published').length)
const draftCount = computed(() => papers.value.filter(p => p.status === 'draft').length)
const archivedCount = computed(() => papers.value.filter(p => p.status === 'archived').length)

// 加载试卷列表
const loadPapers = async () => {
  try {
    isLoading.value = true
    const response = await getPaperList(0, 100, currentFilter.value || undefined)
    papers.value = response.data
  } catch (error: any) {
    toast.error(error.response?.data?.detail || '加载失败')
  } finally {
    isLoading.value = false
  }
}

// 查看详情
const viewDetail = (id: number) => {
  router.push(`/teacher/papers/${id}`)
}

// 前往生成页面
const goToGenerate = () => {
  router.push('/teacher/generate')
}

// 发布试卷
const publishPaper = async (id: number) => {
  try {
    await updatePaperStatus(id, 'published')
    toast.success('发布成功')
    await loadPapers()
  } catch (error: any) {
    toast.error(error.response?.data?.detail || '发布失败')
  }
}

// 删除试卷
const deletePaperConfirm = async (id: number) => {
  if (confirm('确定要删除这份试卷吗？')) {
    try {
      await deletePaper(id)
      toast.success('删除成功')
      await loadPapers()
    } catch (error: any) {
      toast.error(error.response?.data?.detail || '删除失败')
    }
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

// 格式化日期
const formatDate = (dateStr: string) => {
  const date = new Date(dateStr)
  return date.toLocaleDateString('zh-CN', {
    year: 'numeric',
    month: '2-digit',
    day: '2-digit'
  })
}

onMounted(() => {
  loadPapers()
})
</script>
