<template>
  <div class="min-h-screen bg-gray-50 dark:bg-gray-900 py-8 transition-colors duration-200">
    <div class="container mx-auto px-4 max-w-6xl">
      <!-- 页面标题 -->
      <div class="mb-8">
        <h1 class="text-4xl font-bold text-gray-900 dark:text-white">试卷生成器</h1>
        <p class="text-gray-600 dark:text-gray-400 mt-2">配置试卷信息,一键生成A4格式的数学试卷</p>
      </div>

      <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <!-- 左侧配置表单 -->
        <div class="lg:col-span-2">
          <div class="bg-white dark:bg-gray-800 rounded-lg shadow-md p-6">
            <h2 class="text-xl font-semibold mb-6 text-gray-800 dark:text-white">试卷配置</h2>

            <form @submit.prevent="handleGenerate" class="space-y-6">
              <!-- 基本信息 -->
              <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
                <div>
                  <label class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                    年级
                  </label>
                  <select
                    v-model="formData.grade"
                    class="w-full px-3 py-2 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 bg-white dark:bg-gray-700 text-gray-900 dark:text-white"
                  >
                    <option value="grade1">一年级</option>
                    <option value="grade2">二年级</option>
                    <option value="grade3">三年级</option>
                    <option value="grade4">四年级</option>
                    <option value="grade5">五年级</option>
                    <option value="grade6">六年级</option>
                  </select>
                </div>

                <div>
                  <label class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                    试卷标题
                  </label>
                  <input
                    v-model="formData.title"
                    type="text"
                    class="w-full px-3 py-2 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 bg-white dark:bg-gray-700 text-gray-900 dark:text-white"
                    placeholder="如:一年级数学期末测试"
                  />
                </div>

                <div>
                  <label class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                    总分
                  </label>
                  <input
                    v-model.number="formData.total_score"
                    type="number"
                    min="50"
                    max="150"
                    class="w-full px-3 py-2 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 bg-white dark:bg-gray-700 text-gray-900 dark:text-white"
                  />
                </div>

                <div>
                  <label class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                    时长(分钟)
                  </label>
                  <input
                    v-model.number="formData.duration"
                    type="number"
                    min="30"
                    max="120"
                    class="w-full px-3 py-2 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 bg-white dark:bg-gray-700 text-gray-900 dark:text-white"
                  />
                </div>
              </div>

              <!-- 题型配置 -->
              <div>
                <div class="flex items-center justify-between mb-4">
                  <h3 class="text-lg font-semibold text-gray-800 dark:text-white">题型配置</h3>
                  <button
                    type="button"
                    @click="addSection"
                    class="px-3 py-1 bg-blue-500 text-white rounded-lg hover:bg-blue-600 text-sm"
                  >
                    + 添加题型
                  </button>
                </div>

                <div v-for="(section, index) in formData.sections" :key="index" class="mb-4 p-4 border border-gray-200 dark:border-gray-700 rounded-lg">
                  <div class="flex items-center justify-between mb-3">
                    <h4 class="font-medium text-gray-700 dark:text-gray-300">题型 {{ index + 1 }}</h4>
                    <button
                      type="button"
                      @click="removeSection(index)"
                      class="text-red-500 hover:text-red-700"
                    >
                      删除
                    </button>
                  </div>

                  <div class="grid grid-cols-1 md:grid-cols-3 gap-3">
                    <div>
                      <label class="block text-xs text-gray-600 dark:text-gray-400 mb-1">题型名称</label>
                      <input
                        v-model="section.title"
                        type="text"
                        placeholder="如:填空题、计算题"
                        class="w-full px-2 py-1 text-sm border border-gray-300 dark:border-gray-600 rounded bg-white dark:bg-gray-700 text-gray-900 dark:text-white"
                      />
                    </div>

                    <div>
                      <label class="block text-xs text-gray-600 dark:text-gray-400 mb-1">题目数量</label>
                      <input
                        v-model.number="section.total_questions"
                        type="number"
                        min="1"
                        max="50"
                        class="w-full px-2 py-1 text-sm border border-gray-300 dark:border-gray-600 rounded bg-white dark:bg-gray-700 text-gray-900 dark:text-white"
                      />
                    </div>

                    <div>
                      <label class="block text-xs text-gray-600 dark:text-gray-400 mb-1">每题分数</label>
                      <input
                        v-model.number="section.score_per_question"
                        type="number"
                        min="1"
                        max="20"
                        class="w-full px-2 py-1 text-sm border border-gray-300 dark:border-gray-600 rounded bg-white dark:bg-gray-700 text-gray-900 dark:text-white"
                      />
                    </div>

                    <div>
                      <label class="block text-xs text-gray-600 dark:text-gray-400 mb-1">运算类型</label>
                      <select
                        v-model="section.operation_type"
                        class="w-full px-2 py-1 text-sm border border-gray-300 dark:border-gray-600 rounded bg-white dark:bg-gray-700 text-gray-900 dark:text-white"
                      >
                        <option value="addition">加法</option>
                        <option value="subtraction">减法</option>
                        <option value="addition_subtraction">加减混合</option>
                        <option value="multiplication">乘法</option>
                        <option value="division">除法</option>
                        <option value="mixed">四则混合</option>
                      </select>
                    </div>

                    <div>
                      <label class="block text-xs text-gray-600 dark:text-gray-400 mb-1">数值范围</label>
                      <select
                        v-model="section.number_range"
                        class="w-full px-2 py-1 text-sm border border-gray-300 dark:border-gray-600 rounded bg-white dark:bg-gray-700 text-gray-900 dark:text-white"
                      >
                        <option value="within10">10以内</option>
                        <option value="within20">20以内</option>
                        <option value="within50">50以内</option>
                        <option value="within100">100以内</option>
                        <option value="within1000">1000以内</option>
                      </select>
                    </div>

                    <div>
                      <label class="block text-xs text-gray-600 dark:text-gray-400 mb-1">题目格式</label>
                      <select
                        v-model="section.question_format"
                        class="w-full px-2 py-1 text-sm border border-gray-300 dark:border-gray-600 rounded bg-white dark:bg-gray-700 text-gray-900 dark:text-white"
                      >
                        <option value="horizontal">横式</option>
                        <option value="vertical">竖式</option>
                      </select>
                    </div>
                  </div>
                </div>

                <div v-if="formData.sections.length === 0" class="text-center py-8 text-gray-500 dark:text-gray-400">
                  点击"添加题型"开始配置试卷
                </div>
              </div>

              <!-- 提交按钮 -->
              <div class="flex gap-4">
                <button
                  type="submit"
                  :disabled="loading || formData.sections.length === 0"
                  class="flex-1 px-6 py-3 bg-blue-500 text-white rounded-lg hover:bg-blue-600 disabled:bg-gray-400 disabled:cursor-not-allowed transition-colors font-medium"
                >
                  {{ loading ? '生成中...' : '生成试卷' }}
                </button>
              </div>
            </form>
          </div>
        </div>

        <!-- 右侧历史记录 -->
        <div class="lg:col-span-1">
          <div class="bg-white dark:bg-gray-800 rounded-lg shadow-md p-6 sticky top-6">
            <h2 class="text-xl font-semibold mb-4 text-gray-800 dark:text-white">历史记录</h2>

            <div v-if="examList.length > 0" class="space-y-3 max-h-[600px] overflow-y-auto">
              <div
                v-for="exam in examList"
                :key="exam.id"
                class="p-3 border border-gray-200 dark:border-gray-700 rounded-lg hover:bg-gray-50 dark:hover:bg-gray-700 transition-colors"
              >
                <h3 class="font-medium text-gray-900 dark:text-white text-sm">{{ exam.title }}</h3>
                <p class="text-xs text-gray-500 dark:text-gray-400 mt-1">
                  {{ exam.grade }} · {{ exam.total_score }}分 · {{ exam.duration }}分钟
                </p>
                <p class="text-xs text-gray-400 dark:text-gray-500 mt-1">
                  {{ formatDate(exam.created_at) }}
                </p>
                <div class="flex gap-2 mt-2">
                  <a
                    :href="getDownloadUrl(exam.id)"
                    target="_blank"
                    class="text-xs px-2 py-1 bg-green-500 text-white rounded hover:bg-green-600"
                  >
                    下载
                  </a>
                  <button
                    @click="handleDelete(exam.id)"
                    class="text-xs px-2 py-1 bg-red-500 text-white rounded hover:bg-red-600"
                  >
                    删除
                  </button>
                </div>
              </div>
            </div>

            <div v-else class="text-center py-8 text-gray-500 dark:text-gray-400 text-sm">
              暂无历史记录
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted } from 'vue'
import { generateExam, getExamList, downloadExamPdf, deleteExam, type ExamSection } from '../api/exam'
import { useToast } from '../composables/useToast'

const { showToast } = useToast()
const loading = ref(false)
const examList = ref<any[]>([])

const formData = reactive({
  grade: 'grade1',
  title: '数学练习试卷',
  total_score: 100,
  duration: 60,
  sections: [] as ExamSection[]
})

// 添加题型
const addSection = () => {
  formData.sections.push({
    title: '计算题',
    total_questions: 10,
    score_per_question: 5,
    operation_type: 'addition',
    number_range: 'within20',
    question_format: 'horizontal'
  })
}

// 删除题型
const removeSection = (index: number) => {
  formData.sections.splice(index, 1)
}

// 生成试卷
const handleGenerate = async () => {
  // 验证
  if (formData.sections.length === 0) {
    showToast('请至少添加一个题型', 'error')
    return
  }

  // 验证总分
  const totalScore = formData.sections.reduce((sum, s) => sum + s.total_questions * s.score_per_question, 0)
  if (totalScore !== formData.total_score) {
    showToast(`当前题目总分为${totalScore}分,与设置的总分${formData.total_score}分不符`, 'error')
    return
  }

  loading.value = true

  try {
    const response = await generateExam({
      config: formData
    })

    if (response.data.code === 200) {
      showToast('试卷生成成功!', 'success')
      // 刷新列表
      loadExamList()

      // 自动下载
      const examId = response.data.data.id
      window.open(getDownloadUrl(examId), '_blank')
    } else {
      showToast(response.data.message || '生成失败', 'error')
    }
  } catch (error: any) {
    console.error('生成试卷失败:', error)
    showToast(error.response?.data?.detail || '生成失败', 'error')
  } finally {
    loading.value = false
  }
}

// 加载试卷列表
const loadExamList = async () => {
  try {
    const response = await getExamList({ limit: 10 })
    if (response.data.code === 200) {
      examList.value = response.data.data.exams
    }
  } catch (error) {
    console.error('加载试卷列表失败:', error)
  }
}

// 删除试卷
const handleDelete = async (examId: number) => {
  if (!confirm('确定要删除这份试卷吗?')) {
    return
  }

  try {
    const response = await deleteExam(examId)
    if (response.data.code === 200) {
      showToast('删除成功', 'success')
      loadExamList()
    }
  } catch (error) {
    console.error('删除失败:', error)
    showToast('删除失败', 'error')
  }
}

// 获取下载链接
const getDownloadUrl = (examId: number) => {
  return downloadExamPdf(examId)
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

onMounted(() => {
  loadExamList()
  // 默认添加一个题型
  addSection()
})
</script>

<style scoped>
/* 滚动条样式 */
.overflow-y-auto::-webkit-scrollbar {
  width: 6px;
}

.overflow-y-auto::-webkit-scrollbar-thumb {
  background-color: rgba(156, 163, 175, 0.5);
  border-radius: 3px;
}

.overflow-y-auto::-webkit-scrollbar-thumb:hover {
  background-color: rgba(156, 163, 175, 0.7);
}
</style>
