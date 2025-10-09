<template>
  <div class="min-h-screen bg-gray-50 dark:bg-gray-900 py-8 transition-colors duration-200">
    <div class="container mx-auto px-4 max-w-7xl">
      <!-- 页面标题 -->
      <div class="mb-8">
        <h1 class="text-4xl font-bold text-gray-900 dark:text-white">试卷生成器</h1>
        <p class="text-gray-600 dark:text-gray-400 mt-2">选择试卷模板,一键生成A4格式的数学试卷</p>
      </div>

      <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <!-- 左侧模板选择 -->
        <div class="lg:col-span-2">
          <div class="bg-white dark:bg-gray-800 rounded-lg shadow-md p-6">
            <h2 class="text-xl font-semibold mb-6 text-gray-800 dark:text-white">选择试卷模板</h2>

            <form @submit.prevent="handleGenerate" class="space-y-6">
              <!-- 年级选择 -->
              <div>
                <label class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                  年级
                </label>
                <select
                  v-model="selectedGrade"
                  @change="loadTemplates"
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

              <!-- 模板选择 -->
              <div v-if="templates.length > 0">
                <label class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                  试卷模板
                </label>
                <div class="space-y-3">
                  <div
                    v-for="template in templates"
                    :key="template.id"
                    @click="selectTemplate(template)"
                    class="p-4 border-2 rounded-lg cursor-pointer transition-all"
                    :class="selectedTemplate?.id === template.id
                      ? 'border-blue-500 bg-blue-50 dark:bg-blue-900/20'
                      : 'border-gray-200 dark:border-gray-700 hover:border-blue-300'"
                  >
                    <div class="flex items-center justify-between">
                      <div>
                        <h3 class="font-semibold text-gray-900 dark:text-white">{{ template.name }}</h3>
                        <p class="text-sm text-gray-600 dark:text-gray-400 mt-1">
                          {{ template.total_score }}分 · {{ template.duration }}分钟 · {{ template.sections.length }}个题型
                        </p>
                      </div>
                      <div v-if="selectedTemplate?.id === template.id" class="text-blue-500">
                        <svg class="w-6 h-6" fill="currentColor" viewBox="0 0 20 20">
                          <path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clip-rule="evenodd" />
                        </svg>
                      </div>
                    </div>

                    <!-- 题型详情 -->
                    <div v-if="selectedTemplate?.id === template.id" class="mt-4 pt-4 border-t border-gray-200 dark:border-gray-700">
                      <h4 class="text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">题型组成:</h4>
                      <div class="space-y-2">
                        <div
                          v-for="(section, idx) in template.sections"
                          :key="idx"
                          class="text-sm text-gray-600 dark:text-gray-400 flex justify-between"
                        >
                          <span>{{ section.title }} ({{ section.total_questions }}题)</span>
                          <span>{{ section.score_per_question }}分/题</span>
                        </div>
                      </div>
                    </div>
                  </div>
                </div>
              </div>

              <!-- 排版类型选择 -->
              <div v-if="selectedTemplate">
                <label class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                  排版样式
                </label>
                <div class="grid grid-cols-3 gap-3">
                  <div
                    @click="layoutType = 'single'"
                    class="p-3 border-2 rounded-lg cursor-pointer transition-all text-center"
                    :class="layoutType === 'single'
                      ? 'border-blue-500 bg-blue-50 dark:bg-blue-900/20'
                      : 'border-gray-200 dark:border-gray-700 hover:border-blue-300'"
                  >
                    <div class="text-sm font-medium text-gray-900 dark:text-white">单列标准</div>
                    <div class="text-xs text-gray-500 dark:text-gray-400 mt-1">每行2题</div>
                  </div>
                  <div
                    @click="layoutType = 'double'"
                    class="p-3 border-2 rounded-lg cursor-pointer transition-all text-center"
                    :class="layoutType === 'double'
                      ? 'border-blue-500 bg-blue-50 dark:bg-blue-900/20'
                      : 'border-gray-200 dark:border-gray-700 hover:border-blue-300'"
                  >
                    <div class="text-sm font-medium text-gray-900 dark:text-white">双列分栏</div>
                    <div class="text-xs text-gray-500 dark:text-gray-400 mt-1">左右分栏</div>
                  </div>
                  <div
                    @click="layoutType = 'compact'"
                    class="p-3 border-2 rounded-lg cursor-pointer transition-all text-center"
                    :class="layoutType === 'compact'
                      ? 'border-blue-500 bg-blue-50 dark:bg-blue-900/20'
                      : 'border-gray-200 dark:border-gray-700 hover:border-blue-300'"
                  >
                    <div class="text-sm font-medium text-gray-900 dark:text-white">紧凑型</div>
                    <div class="text-xs text-gray-500 dark:text-gray-400 mt-1">每行3题</div>
                  </div>
                </div>
              </div>

              <!-- 自定义标题(可选) -->
              <div v-if="selectedTemplate">
                <label class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                  自定义标题(可选)
                </label>
                <input
                  v-model="customTitle"
                  type="text"
                  :placeholder="selectedTemplate.name"
                  class="w-full px-3 py-2 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 bg-white dark:bg-gray-700 text-gray-900 dark:text-white"
                />
              </div>

              <!-- 按钮 -->
              <div class="flex gap-4">
                <button
                  type="button"
                  @click="handlePreview"
                  :disabled="loading || !selectedTemplate"
                  class="flex-1 px-6 py-3 bg-purple-500 text-white rounded-lg hover:bg-purple-600 disabled:bg-gray-400 disabled:cursor-not-allowed transition-colors font-medium"
                >
                  {{ loading ? '预览中...' : '预览题目' }}
                </button>
                <button
                  type="submit"
                  :disabled="loading || !selectedTemplate"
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
                  <button
                    @click="handlePreviewPdf(exam.id)"
                    class="text-xs px-2 py-1 bg-purple-500 text-white rounded hover:bg-purple-600"
                  >
                    预览
                  </button>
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

    <!-- 题目预览弹窗 -->
    <div v-if="showQuestionPreview" class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50 p-4">
      <div class="bg-white dark:bg-gray-800 rounded-lg shadow-xl max-w-4xl w-full max-h-[90vh] overflow-hidden">
        <div class="p-6 border-b border-gray-200 dark:border-gray-700 flex justify-between items-center">
          <h2 class="text-2xl font-bold text-gray-900 dark:text-white">题目预览</h2>
          <button @click="showQuestionPreview = false" class="text-gray-500 hover:text-gray-700 dark:text-gray-400 dark:hover:text-gray-200">
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
            </svg>
          </button>
        </div>

        <div v-if="previewData" class="p-6 overflow-y-auto max-h-[calc(90vh-180px)]">
          <div class="border-b border-gray-200 dark:border-gray-700 pb-4 mb-4">
            <h3 class="text-xl font-medium text-gray-900 dark:text-white">{{ previewData.config.title }}</h3>
            <p class="text-sm text-gray-500 dark:text-gray-400 mt-2">
              总分:{{ previewData.config.total_score }}分 · 时长:{{ previewData.config.duration }}分钟 ·
              题目总数:{{ previewData.total_questions }}题 · 排版:{{ getLayoutName(previewData.config.layout_type) }}
            </p>
          </div>

          <div v-for="(section, idx) in getSections(previewData.questions)" :key="idx" class="mb-6">
            <h4 class="text-lg font-medium text-gray-700 dark:text-gray-300 mb-3">{{ section.title }}</h4>
            <div class="grid grid-cols-2 gap-3">
              <div
                v-for="q in section.questions"
                :key="q.index"
                class="text-sm text-gray-600 dark:text-gray-400 p-2 bg-gray-50 dark:bg-gray-700 rounded"
              >
                {{ q.index }}. {{ q.content }} = ______
              </div>
            </div>
          </div>
        </div>

        <div class="p-6 border-t border-gray-200 dark:border-gray-700 flex justify-end gap-3">
          <button
            @click="showQuestionPreview = false"
            class="px-4 py-2 bg-gray-500 text-white rounded-lg hover:bg-gray-600"
          >
            关闭
          </button>
        </div>
      </div>
    </div>

    <!-- PDF预览弹窗 -->
    <div v-if="showPdfPreview" class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50 p-4">
      <div class="bg-white dark:bg-gray-800 rounded-lg shadow-xl max-w-6xl w-full max-h-[95vh] overflow-hidden flex flex-col">
        <div class="p-6 border-b border-gray-200 dark:border-gray-700 flex justify-between items-center">
          <h2 class="text-2xl font-bold text-gray-900 dark:text-white">试卷预览</h2>
          <button @click="closePdfPreview" class="text-gray-500 hover:text-gray-700 dark:text-gray-400 dark:hover:text-gray-200">
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
            </svg>
          </button>
        </div>

        <div class="flex-1 overflow-hidden">
          <iframe
            v-if="pdfPreviewUrl"
            :src="pdfPreviewUrl"
            class="w-full h-full border-0"
            title="PDF预览"
          ></iframe>
        </div>

        <div class="p-6 border-t border-gray-200 dark:border-gray-700 flex justify-between items-center">
          <div class="text-sm text-gray-600 dark:text-gray-400">
            提示: 确认试卷无误后,可点击下载保存到本地
          </div>
          <div class="flex gap-3">
            <button
              @click="closePdfPreview"
              class="px-4 py-2 bg-gray-500 text-white rounded-lg hover:bg-gray-600"
            >
              关闭
            </button>
            <a
              v-if="currentExamId"
              :href="getDownloadUrl(currentExamId)"
              download
              class="px-4 py-2 bg-green-500 text-white rounded-lg hover:bg-green-600"
            >
              下载PDF
            </a>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { generateExam, getExamList, getExamTemplates, downloadExamPdf, deleteExam, previewExam } from '../api/exam'
import { useToast } from '../composables/useToast'

// 定义类型
interface Question {
  index: number
  content: string
  section_title: string
}

interface Section {
  title: string
  questions: Question[]
}

const { showToast } = useToast()
const loading = ref(false)
const examList = ref<any[]>([])
const selectedGrade = ref('grade1')
const templates = ref<any[]>([])
const selectedTemplate = ref<any>(null)
const customTitle = ref('')
const layoutType = ref('single')
const previewData = ref<any>(null)
const showQuestionPreview = ref(false)
const showPdfPreview = ref(false)
const pdfPreviewUrl = ref('')
const currentExamId = ref<number | null>(null)

// 加载模板
const loadTemplates = async () => {
  try {
    const response = await getExamTemplates(selectedGrade.value)
    if (response.data.code === 200) {
      templates.value = response.data.data.templates
      selectedTemplate.value = null
      customTitle.value = ''
      previewData.value = null
    }
  } catch (error) {
    console.error('加载模板失败:', error)
    showToast('加载模板失败', 'error')
  }
}

// 选择模板
const selectTemplate = (template: any) => {
  selectedTemplate.value = template
  previewData.value = null
}

// 预览题目
const handlePreview = async () => {
  if (!selectedTemplate.value) {
    showToast('请选择试卷模板', 'error')
    return
  }

  loading.value = true

  try {
    const config = {
      grade: selectedTemplate.value.grade,
      title: customTitle.value || selectedTemplate.value.name,
      total_score: selectedTemplate.value.total_score,
      duration: selectedTemplate.value.duration,
      layout_type: layoutType.value,
      sections: selectedTemplate.value.sections
    }

    const response = await previewExam({ config })

    if (response.data.code === 200) {
      previewData.value = response.data.data
      showQuestionPreview.value = true
      showToast('预览生成成功!', 'success')
    } else {
      showToast(response.data.message || '预览失败', 'error')
    }
  } catch (error: any) {
    console.error('预览试卷失败:', error)
    showToast(error.response?.data?.detail || '预览失败', 'error')
  } finally {
    loading.value = false
  }
}

// 生成试卷
const handleGenerate = async () => {
  if (!selectedTemplate.value) {
    showToast('请选择试卷模板', 'error')
    return
  }

  loading.value = true

  try {
    const config = {
      grade: selectedTemplate.value.grade,
      title: customTitle.value || selectedTemplate.value.name,
      total_score: selectedTemplate.value.total_score,
      duration: selectedTemplate.value.duration,
      layout_type: layoutType.value,
      sections: selectedTemplate.value.sections
    }

    const response = await generateExam({ config })

    if (response.data.code === 200) {
      showToast('试卷生成成功!', 'success')

      // 刷新列表
      loadExamList()

      // 显示PDF预览而不是自动下载
      const examId = response.data.data.id
      currentExamId.value = examId
      pdfPreviewUrl.value = getDownloadUrl(examId)
      showPdfPreview.value = true

      // 重置选择
      customTitle.value = ''
      previewData.value = null
      showQuestionPreview.value = false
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

// 预览历史记录中的PDF
const handlePreviewPdf = (examId: number) => {
  currentExamId.value = examId
  pdfPreviewUrl.value = getDownloadUrl(examId)
  showPdfPreview.value = true
}

// 关闭PDF预览
const closePdfPreview = () => {
  showPdfPreview.value = false
  pdfPreviewUrl.value = ''
  currentExamId.value = null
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

// 获取排版名称
const getLayoutName = (layout: string) => {
  const names: any = {
    single: '单列标准',
    double: '双列分栏',
    compact: '紧凑型'
  }
  return names[layout] || layout
}

// 按题型分组题目
const getSections = (questions: Question[]): Section[] => {
  const sections: Record<string, Section> = {}
  questions.forEach((q: Question) => {
    if (!sections[q.section_title]) {
      sections[q.section_title] = {
        title: q.section_title,
        questions: []
      }
    }
    sections[q.section_title]?.questions.push(q)
  })
  return Object.values(sections)
}

onMounted(() => {
  loadTemplates()
  loadExamList()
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
