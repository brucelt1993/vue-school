<template>
  <div class="min-h-screen bg-gray-50">
    <div class="container mx-auto px-4 py-8 max-w-6xl">
      <h1 class="text-4xl font-bold text-gray-900 mb-2">错题本</h1>
      <p class="text-gray-600 mb-8">回顾和巩固错题,提升学习效果</p>

      <!-- 统计卡片 -->
      <div class="grid grid-cols-1 md:grid-cols-4 gap-4 mb-8">
        <div class="bg-white rounded-lg shadow-md p-6">
          <div class="text-gray-600 text-sm mb-1">总错题数</div>
          <div class="text-3xl font-bold text-gray-900">{{ stats.total }}</div>
        </div>
        <div class="bg-white rounded-lg shadow-md p-6">
          <div class="text-gray-600 text-sm mb-1">未掌握</div>
          <div class="text-3xl font-bold text-red-600">{{ stats.not_mastered }}</div>
        </div>
        <div class="bg-white rounded-lg shadow-md p-6">
          <div class="text-gray-600 text-sm mb-1">已掌握</div>
          <div class="text-3xl font-bold text-green-600">{{ stats.mastered }}</div>
        </div>
        <div class="bg-white rounded-lg shadow-md p-6">
          <div class="text-gray-600 text-sm mb-1">掌握率</div>
          <div class="text-3xl font-bold text-blue-600">{{ stats.mastery_rate }}%</div>
        </div>
      </div>

      <!-- 筛选栏 -->
      <div class="bg-white rounded-lg shadow-md p-4 mb-6">
        <div class="flex items-center gap-4">
          <span class="text-gray-700 font-medium">筛选:</span>
          <button
            @click="filterStatus = undefined"
            :class="filterStatus === undefined ? 'bg-blue-500 text-white' : 'bg-gray-200 text-gray-700'"
            class="px-4 py-2 rounded-lg transition-colors"
          >
            全部 ({{ stats.total }})
          </button>
          <button
            @click="filterStatus = 0"
            :class="filterStatus === 0 ? 'bg-red-500 text-white' : 'bg-gray-200 text-gray-700'"
            class="px-4 py-2 rounded-lg transition-colors"
          >
            未掌握 ({{ stats.not_mastered }})
          </button>
          <button
            @click="filterStatus = 1"
            :class="filterStatus === 1 ? 'bg-green-500 text-white' : 'bg-gray-200 text-gray-700'"
            class="px-4 py-2 rounded-lg transition-colors"
          >
            已掌握 ({{ stats.mastered }})
          </button>
        </div>
      </div>

      <!-- 加载状态 -->
      <div v-if="loading" class="text-center py-12">
        <div class="inline-block animate-spin rounded-full h-12 w-12 border-b-2 border-blue-500"></div>
        <p class="text-gray-600 mt-4">加载中...</p>
      </div>

      <!-- 错题列表 -->
      <div v-else-if="wrongQuestions.length > 0" class="space-y-4">
        <div
          v-for="question in wrongQuestions"
          :key="question.id"
          class="bg-white rounded-lg shadow-md p-6 hover:shadow-lg transition-shadow"
        >
          <div class="flex items-start justify-between">
            <div class="flex-1">
              <!-- 题目 -->
              <div class="mb-4">
                <div class="text-lg font-medium text-gray-900 mb-2">
                  {{ question.question_content }} = ?
                </div>
                <div class="flex items-center gap-6 text-sm">
                  <div class="flex items-center gap-2">
                    <span class="text-gray-600">你的答案:</span>
                    <span class="text-red-600 font-medium">{{ question.wrong_answer }}</span>
                  </div>
                  <div class="flex items-center gap-2">
                    <span class="text-gray-600">正确答案:</span>
                    <span class="text-green-600 font-medium">{{ question.correct_answer }}</span>
                  </div>
                  <div class="flex items-center gap-2">
                    <span class="text-gray-600">错误次数:</span>
                    <span class="text-orange-600 font-medium">{{ question.wrong_count }}</span>
                  </div>
                </div>
              </div>

              <!-- 时间信息 -->
              <div class="text-xs text-gray-500">
                最后错误时间: {{ formatDate(question.updated_at) }}
              </div>
            </div>

            <!-- 操作按钮 -->
            <div class="flex flex-col gap-2 ml-4">
              <button
                v-if="question.is_mastered === 0"
                @click="markAsMastered(question.id)"
                class="px-4 py-2 bg-green-500 text-white rounded-lg hover:bg-green-600 transition-colors text-sm"
              >
                标记已掌握
              </button>
              <button
                v-else
                @click="markAsNotMastered(question.id)"
                class="px-4 py-2 bg-gray-500 text-white rounded-lg hover:bg-gray-600 transition-colors text-sm"
              >
                取消掌握
              </button>
              <button
                @click="deleteQuestion(question.id)"
                class="px-4 py-2 bg-red-500 text-white rounded-lg hover:bg-red-600 transition-colors text-sm"
              >
                删除
              </button>
            </div>
          </div>

          <!-- 掌握状态标签 -->
          <div
            v-if="question.is_mastered === 1"
            class="inline-block mt-4 px-3 py-1 bg-green-100 text-green-700 rounded-full text-sm"
          >
            ✓ 已掌握
          </div>
        </div>
      </div>

      <!-- 空状态 -->
      <div v-else class="text-center py-12">
        <div class="text-6xl mb-4">📚</div>
        <p class="text-gray-600 text-lg">暂无错题记录</p>
        <p class="text-gray-500 text-sm mt-2">做练习时答错的题目会自动收集到这里</p>
      </div>

      <!-- 分页 -->
      <div v-if="total > pageSize" class="flex justify-center items-center gap-4 mt-8">
        <button
          @click="prevPage"
          :disabled="currentPage === 1"
          :class="currentPage === 1 ? 'opacity-50 cursor-not-allowed' : 'hover:bg-gray-100'"
          class="px-4 py-2 border border-gray-300 rounded-lg transition-colors"
        >
          上一页
        </button>
        <span class="text-gray-600">
          第 {{ currentPage }} / {{ totalPages }} 页
        </span>
        <button
          @click="nextPage"
          :disabled="currentPage === totalPages"
          :class="currentPage === totalPages ? 'opacity-50 cursor-not-allowed' : 'hover:bg-gray-100'"
          class="px-4 py-2 border border-gray-300 rounded-lg transition-colors"
        >
          下一页
        </button>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, watch, computed } from 'vue'
import { getWrongQuestionList, getWrongQuestionStats, updateWrongQuestion, deleteWrongQuestion, type WrongQuestion, type WrongQuestionStats } from '../api/wrongQuestion'

// 数据
const loading = ref(false)
const wrongQuestions = ref<WrongQuestion[]>([])
const stats = ref<WrongQuestionStats>({
  total: 0,
  not_mastered: 0,
  mastered: 0,
  mastery_rate: 0,
  most_wrong: []
})

// 筛选和分页
const filterStatus = ref<number | undefined>(undefined)
const currentPage = ref(1)
const pageSize = ref(10)
const total = ref(0)

const totalPages = computed(() => Math.ceil(total.value / pageSize.value))

// 加载错题列表
const loadWrongQuestions = async () => {
  loading.value = true
  try {
    const res = await getWrongQuestionList(currentPage.value, pageSize.value, filterStatus.value)
    if (res.data.code === 200) {
      wrongQuestions.value = res.data.data.wrong_questions
      total.value = res.data.data.total
    }
  } catch (error) {
    console.error('加载错题列表失败:', error)
  } finally {
    loading.value = false
  }
}

// 加载统计数据
const loadStats = async () => {
  try {
    const res = await getWrongQuestionStats()
    if (res.data.code === 200) {
      stats.value = res.data.data
    }
  } catch (error) {
    console.error('加载统计数据失败:', error)
  }
}

// 标记为已掌握
const markAsMastered = async (id: number) => {
  try {
    const res = await updateWrongQuestion(id, 1)
    if (res.data.code === 200) {
      await loadWrongQuestions()
      await loadStats()
    }
  } catch (error) {
    console.error('更新失败:', error)
  }
}

// 标记为未掌握
const markAsNotMastered = async (id: number) => {
  try {
    const res = await updateWrongQuestion(id, 0)
    if (res.data.code === 200) {
      await loadWrongQuestions()
      await loadStats()
    }
  } catch (error) {
    console.error('更新失败:', error)
  }
}

// 删除错题
const deleteQuestion = async (id: number) => {
  if (!confirm('确定要删除这道错题吗?')) return

  try {
    const res = await deleteWrongQuestion(id)
    if (res.data.code === 200) {
      await loadWrongQuestions()
      await loadStats()
    }
  } catch (error) {
    console.error('删除失败:', error)
  }
}

// 分页
const prevPage = () => {
  if (currentPage.value > 1) {
    currentPage.value--
  }
}

const nextPage = () => {
  if (currentPage.value < totalPages.value) {
    currentPage.value++
  }
}

// 格式化日期
const formatDate = (dateStr: string) => {
  const date = new Date(dateStr)
  return date.toLocaleString('zh-CN', {
    year: 'numeric',
    month: '2-digit',
    day: '2-digit',
    hour: '2-digit',
    minute: '2-digit'
  })
}

// 监听筛选变化
watch(filterStatus, () => {
  currentPage.value = 1
  loadWrongQuestions()
})

// 监听页码变化
watch(currentPage, () => {
  loadWrongQuestions()
})

// 初始化
onMounted(() => {
  loadStats()
  loadWrongQuestions()
})
</script>