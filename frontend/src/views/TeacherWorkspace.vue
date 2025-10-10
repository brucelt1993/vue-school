<template>
  <div class="container mx-auto px-4 sm:px-6 py-6 sm:py-8">
    <!-- 页头 -->
    <div class="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4 mb-6 sm:mb-8">
      <div>
        <h1 class="text-2xl sm:text-3xl font-bold text-gray-800 dark:text-gray-100">🎓 教师工作台</h1>
        <p class="text-sm sm:text-base text-gray-600 dark:text-gray-400 mt-1 sm:mt-2">AI智能出题，轻松创建试卷</p>
      </div>
      <button
        @click="goToGenerate"
        class="w-full sm:w-auto px-4 sm:px-6 py-2.5 sm:py-3 bg-gradient-to-r from-blue-500 to-purple-500 text-white font-semibold rounded-lg hover:from-blue-600 hover:to-purple-600 transition flex items-center justify-center gap-2"
      >
        <Plus :size="20" />
        <span>AI生成试卷</span>
      </button>
    </div>

    <!-- 统计卡片 -->
    <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 sm:gap-6 mb-6 sm:mb-8">
      <div class="bg-gradient-to-br from-blue-500 to-blue-600 rounded-xl p-6 text-white">
        <div class="flex items-center justify-between">
          <div>
            <p class="text-blue-100 text-sm">全部试卷</p>
            <p class="text-3xl font-bold mt-1">{{ totalPapers }}</p>
          </div>
          <div class="w-12 h-12 bg-white bg-opacity-20 rounded-lg flex items-center justify-center">
            <FileStack :size="24" />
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
            <CheckCircle :size="24" />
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
            <FileEdit :size="24" />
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
            <Archive :size="24" />
          </div>
        </div>
      </div>
    </div>

    <!-- 筛选和搜索 -->
    <div class="bg-white dark:bg-gray-800 rounded-xl shadow-sm p-4 sm:p-6 mb-4 sm:mb-6">
      <div class="flex gap-2 sm:gap-4 overflow-x-auto pb-2 -mb-2 scrollbar-hide">
        <button
          v-for="filter in filters"
          :key="filter.value"
          @click="currentFilter = filter.value; loadPapers()"
          class="px-3 sm:px-4 py-2 rounded-lg transition whitespace-nowrap flex-shrink-0"
          :class="currentFilter === filter.value
            ? 'bg-blue-500 text-white'
            : 'bg-gray-100 dark:bg-gray-700 text-gray-700 dark:text-gray-200 hover:bg-gray-200 dark:hover:bg-gray-600'"
        >
          {{ filter.label }}
        </button>
      </div>
    </div>

    <!-- 试卷列表 -->
    <div v-if="isLoading" class="space-y-4">
      <SkeletonLoader type="list-item" v-for="i in 3" :key="i" />
    </div>

    <div v-else-if="papers.length === 0" class="bg-white dark:bg-gray-800 rounded-xl shadow-sm">
      <EmptyState
        :icon="FileText"
        title="暂无试卷"
        description="您还没有创建任何试卷，点击下方按钮开始AI智能出题吧！"
        action-text="立即创建"
        :action-icon="Plus"
        @action="goToGenerate"
      />
    </div>

    <div v-else class="space-y-4">
      <div
        v-for="(paper, index) in papers"
        :key="paper.id"
        class="bg-white dark:bg-gray-800 rounded-xl shadow-sm p-6 hover:shadow-md transition-all duration-200 cursor-pointer animate-fade-in-up opacity-0"
        :class="`stagger-${Math.min(index + 1, 10)}`"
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
                <Tag :size="16" />
                {{ paper.grade }}
              </span>
              <span class="flex items-center gap-1">
                <FileText :size="16" />
                {{ paper.total_questions }}题
              </span>
              <span class="flex items-center gap-1">
                <Clock :size="16" />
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
import { FileText, CheckCircle, FileEdit, Archive, Plus, Tag, FileStack, Clock } from 'lucide-vue-next'
import SkeletonLoader from '@/components/SkeletonLoader.vue'
import EmptyState from '@/components/EmptyState.vue'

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
