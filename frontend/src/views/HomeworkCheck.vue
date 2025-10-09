<template>
  <div class="container mx-auto px-4 py-8 max-w-6xl">
    <!-- 页面标题 -->
    <div class="flex items-center justify-between mb-8">
      <div>
        <h1 class="text-3xl font-bold text-gray-800">📸 AI作业批改</h1>
        <p class="text-gray-600 mt-2">拍照上传作业,AI智能批改</p>
      </div>
      <button
        v-if="homeworkList.length > 0"
        @click="showHistory = !showHistory"
        class="px-4 py-2 bg-blue-500 text-white rounded-lg hover:bg-blue-600 transition"
      >
        {{ showHistory ? '返回上传' : '历史记录' }}
      </button>
    </div>

    <!-- 上传区域 -->
    <div v-if="!showHistory" class="bg-white rounded-xl shadow-lg p-8">
      <!-- 文件上传 -->
      <div
        class="border-2 border-dashed border-gray-300 rounded-lg p-12 text-center hover:border-blue-400 transition cursor-pointer"
        :class="{ 'border-blue-500 bg-blue-50': isDragging }"
        @dragover.prevent="isDragging = true"
        @dragleave="isDragging = false"
        @drop.prevent="handleDrop"
        @click="$refs.fileInput.click()"
      >
        <input
          ref="fileInput"
          type="file"
          accept="image/*"
          class="hidden"
          @change="handleFileSelect"
        />

        <div v-if="!selectedFile">
          <svg class="mx-auto h-16 w-16 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 16a4 4 0 01-.88-7.903A5 5 0 1115.9 6L16 6a5 5 0 011 9.9M15 13l-3-3m0 0l-3 3m3-3v12" />
          </svg>
          <p class="mt-4 text-lg text-gray-600">点击或拖拽图片到此处</p>
          <p class="mt-2 text-sm text-gray-500">支持 JPG、PNG 格式</p>
        </div>

        <div v-else>
          <img :src="previewUrl" alt="预览" class="max-h-96 mx-auto rounded-lg" />
          <p class="mt-4 text-gray-600">{{ selectedFile.name }}</p>
          <button
            @click.stop="clearFile"
            class="mt-2 px-4 py-2 bg-gray-500 text-white rounded-lg hover:bg-gray-600"
          >
            重新选择
          </button>
        </div>
      </div>

      <!-- 作业标题 -->
      <div class="mt-6">
        <label class="block text-sm font-medium text-gray-700 mb-2">作业标题(可选)</label>
        <input
          v-model="title"
          type="text"
          placeholder="例如:口算练习 第1页"
          class="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
        />
      </div>

      <!-- 上传按钮 -->
      <button
        @click="uploadAndCheck"
        :disabled="!selectedFile || isUploading"
        class="mt-6 w-full py-3 bg-gradient-to-r from-blue-500 to-purple-500 text-white font-semibold rounded-lg hover:from-blue-600 hover:to-purple-600 disabled:opacity-50 disabled:cursor-not-allowed transition"
      >
        <span v-if="isUploading" class="flex items-center justify-center">
          <svg class="animate-spin h-5 w-5 mr-2" fill="none" viewBox="0 0 24 24">
            <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
            <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
          </svg>
          {{ uploadStatus }}
        </span>
        <span v-else>开始批改</span>
      </button>
    </div>

    <!-- 批改结果 -->
    <div v-if="checkResult && !showHistory" class="mt-8 bg-white rounded-xl shadow-lg p-8">
      <h2 class="text-2xl font-bold text-gray-800 mb-6">批改结果</h2>

      <!-- 统计卡片 -->
      <div class="grid grid-cols-1 md:grid-cols-4 gap-4 mb-8">
        <div class="bg-gradient-to-br from-blue-500 to-blue-600 rounded-lg p-6 text-white">
          <div class="text-3xl font-bold">{{ checkResult.total_questions }}</div>
          <div class="text-blue-100 mt-1">总题数</div>
        </div>
        <div class="bg-gradient-to-br from-green-500 to-green-600 rounded-lg p-6 text-white">
          <div class="text-3xl font-bold">{{ checkResult.correct_count }}</div>
          <div class="text-green-100 mt-1">正确</div>
        </div>
        <div class="bg-gradient-to-br from-red-500 to-red-600 rounded-lg p-6 text-white">
          <div class="text-3xl font-bold">{{ checkResult.wrong_count }}</div>
          <div class="text-red-100 mt-1">错误</div>
        </div>
        <div class="bg-gradient-to-br from-yellow-500 to-yellow-600 rounded-lg p-6 text-white">
          <div class="text-3xl font-bold">{{ checkResult.score }}</div>
          <div class="text-yellow-100 mt-1">得分</div>
        </div>
      </div>

      <!-- AI评价 -->
      <div class="bg-blue-50 border-l-4 border-blue-500 rounded-lg p-6 mb-8">
        <div class="flex items-start">
          <svg class="h-6 w-6 text-blue-500 mr-3 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9.663 17h4.673M12 3v1m6.364 1.636l-.707.707M21 12h-1M4 12H3m3.343-5.657l-.707-.707m2.828 9.9a5 5 0 117.072 0l-.548.547A3.374 3.374 0 0014 18.469V19a2 2 0 11-4 0v-.531c0-.895-.356-1.754-.988-2.386l-.548-.547z" />
          </svg>
          <div>
            <h3 class="font-semibold text-gray-800 mb-2">AI老师的评价</h3>
            <p class="text-gray-700 leading-relaxed">{{ checkResult.ai_feedback }}</p>
          </div>
        </div>
      </div>

      <!-- 题目详情 -->
      <div class="space-y-4">
        <h3 class="text-xl font-bold text-gray-800 mb-4">题目详情</h3>
        <div
          v-for="question in checkResult.questions"
          :key="question.id"
          class="border rounded-lg p-4"
          :class="{
            'border-green-300 bg-green-50': question.is_correct === 1,
            'border-red-300 bg-red-50': question.is_correct === 2,
            'border-gray-300 bg-gray-50': question.is_correct === 0
          }"
        >
          <div class="flex items-start">
            <!-- 题号 -->
            <div class="flex-shrink-0 w-8 h-8 rounded-full flex items-center justify-center text-white font-bold"
              :class="{
                'bg-green-500': question.is_correct === 1,
                'bg-red-500': question.is_correct === 2,
                'bg-gray-400': question.is_correct === 0
              }"
            >
              {{ question.question_index }}
            </div>

            <div class="ml-4 flex-1">
              <!-- 题目 -->
              <div class="text-lg font-semibold text-gray-800 mb-2">
                {{ question.question_content }} = ?
              </div>

              <!-- 答案对比 -->
              <div class="grid grid-cols-2 gap-4 mb-2">
                <div>
                  <span class="text-sm text-gray-600">学生答案: </span>
                  <span class="font-semibold" :class="{
                    'text-green-600': question.is_correct === 1,
                    'text-red-600': question.is_correct === 2,
                    'text-gray-500': question.is_correct === 0
                  }">
                    {{ question.student_answer || '未作答' }}
                  </span>
                </div>
                <div>
                  <span class="text-sm text-gray-600">正确答案: </span>
                  <span class="font-semibold text-blue-600">{{ question.correct_answer }}</span>
                </div>
              </div>

              <!-- 错题讲解 -->
              <div v-if="question.is_correct === 2 && question.explanation" class="mt-3 p-3 bg-white rounded border border-red-200">
                <div class="flex items-start">
                  <svg class="h-5 w-5 text-red-500 mr-2 flex-shrink-0 mt-0.5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 6.253v13m0-13C10.832 5.477 9.246 5 7.5 5S4.168 5.477 3 6.253v13C4.168 18.477 5.754 18 7.5 18s3.332.477 4.5 1.253m0-13C13.168 5.477 14.754 5 16.5 5c1.747 0 3.332.477 4.5 1.253v13C19.832 18.477 18.247 18 16.5 18c-1.746 0-3.332.477-4.5 1.253" />
                  </svg>
                  <div>
                    <div class="text-sm font-semibold text-red-600 mb-1">AI讲解</div>
                    <div class="text-sm text-gray-700">{{ question.explanation }}</div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- 操作按钮 -->
      <div class="mt-8 flex gap-4">
        <button
          @click="resetForm"
          class="flex-1 py-3 bg-blue-500 text-white font-semibold rounded-lg hover:bg-blue-600 transition"
        >
          批改新作业
        </button>
        <button
          @click="viewHistory"
          class="flex-1 py-3 bg-gray-500 text-white font-semibold rounded-lg hover:bg-gray-600 transition"
        >
          查看历史记录
        </button>
      </div>
    </div>

    <!-- 历史记录 -->
    <div v-if="showHistory" class="bg-white rounded-xl shadow-lg p-8">
      <h2 class="text-2xl font-bold text-gray-800 mb-6">历史记录</h2>

      <div v-if="isLoadingHistory" class="text-center py-12">
        <svg class="animate-spin h-12 w-12 mx-auto text-blue-500" fill="none" viewBox="0 0 24 24">
          <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
          <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
        </svg>
        <p class="mt-4 text-gray-600">加载中...</p>
      </div>

      <div v-else-if="homeworkList.length === 0" class="text-center py-12">
        <svg class="mx-auto h-16 w-16 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
        </svg>
        <p class="mt-4 text-gray-600">暂无批改记录</p>
      </div>

      <div v-else class="space-y-4">
        <div
          v-for="homework in homeworkList"
          :key="homework.id"
          class="border rounded-lg p-6 hover:shadow-md transition cursor-pointer"
          @click="viewHomeworkDetail(homework.id)"
        >
          <div class="flex items-center justify-between">
            <div class="flex-1">
              <h3 class="text-lg font-semibold text-gray-800">{{ homework.title || '未命名作业' }}</h3>
              <p class="text-sm text-gray-500 mt-1">{{ formatDate(homework.created_at) }}</p>
            </div>
            <div class="flex items-center gap-4">
              <div v-if="homework.status === 'completed'" class="text-center">
                <div class="text-2xl font-bold text-blue-600">{{ homework.score }}</div>
                <div class="text-xs text-gray-500">得分</div>
              </div>
              <div class="text-center">
                <div class="text-2xl font-bold text-green-600">{{ homework.correct_count }}</div>
                <div class="text-xs text-gray-500">正确</div>
              </div>
              <div class="text-center">
                <div class="text-2xl font-bold text-red-600">{{ homework.wrong_count }}</div>
                <div class="text-xs text-gray-500">错误</div>
              </div>
              <span
                class="px-3 py-1 rounded-full text-sm font-semibold"
                :class="{
                  'bg-green-100 text-green-600': homework.status === 'completed',
                  'bg-yellow-100 text-yellow-600': homework.status === 'processing',
                  'bg-gray-100 text-gray-600': homework.status === 'pending',
                  'bg-red-100 text-red-600': homework.status === 'failed'
                }"
              >
                {{ getStatusText(homework.status) }}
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
import { uploadHomework, checkHomework, getHomeworkList, type HomeworkCheckResult, type Homework } from '@/api/homework'
import { useToast } from '@/composables/useToast'

const toast = useToast()

// 上传相关
const selectedFile = ref<File | null>(null)
const previewUrl = ref<string>('')
const title = ref<string>('')
const isDragging = ref(false)
const isUploading = ref(false)
const uploadStatus = ref<string>('上传中...')

// 批改结果
const checkResult = ref<HomeworkCheckResult | null>(null)

// 历史记录
const showHistory = ref(false)
const homeworkList = ref<Homework[]>([])
const isLoadingHistory = ref(false)

// 文件选择处理
const handleFileSelect = (event: Event) => {
  const target = event.target as HTMLInputElement
  if (target.files && target.files[0]) {
    selectFile(target.files[0])
  }
}

// 拖拽处理
const handleDrop = (event: DragEvent) => {
  isDragging.value = false
  if (event.dataTransfer?.files && event.dataTransfer.files[0]) {
    selectFile(event.dataTransfer.files[0])
  }
}

// 选择文件
const selectFile = (file: File) => {
  // 验证文件类型
  if (!file.type.startsWith('image/')) {
    toast.error('请选择图片文件')
    return
  }

  // 验证文件大小 (最大10MB)
  if (file.size > 10 * 1024 * 1024) {
    toast.error('图片大小不能超过10MB')
    return
  }

  selectedFile.value = file
  previewUrl.value = URL.createObjectURL(file)
}

// 清除文件
const clearFile = () => {
  selectedFile.value = null
  previewUrl.value = ''
  if (previewUrl.value) {
    URL.revokeObjectURL(previewUrl.value)
  }
}

// 上传并批改
const uploadAndCheck = async () => {
  if (!selectedFile.value) {
    toast.error('请先选择作业图片')
    return
  }

  try {
    isUploading.value = true
    uploadStatus.value = '上传中...'

    // 1. 上传图片
    const uploadResponse = await uploadHomework(selectedFile.value, title.value)
    const uploadResult = uploadResponse.data
    console.log('上传成功:', uploadResult)

    uploadStatus.value = 'AI识别中...'

    // 2. 批改作业
    const checkResponse = await checkHomework(uploadResult.id)
    const result = checkResponse.data
    console.log('批改成功:', result)

    checkResult.value = result
    toast.success('批改完成!')

    // 清空表单
    clearFile()
    title.value = ''

  } catch (error: any) {
    console.error('批改失败:', error)
    toast.error(error.response?.data?.detail || '批改失败,请重试')
  } finally {
    isUploading.value = false
  }
}

// 重置表单
const resetForm = () => {
  checkResult.value = null
  clearFile()
  title.value = ''
  showHistory.value = false
}

// 查看历史
const viewHistory = async () => {
  showHistory.value = true
  await loadHistory()
}

// 加载历史记录
const loadHistory = async () => {
  try {
    isLoadingHistory.value = true
    const response = await getHomeworkList()
    homeworkList.value = response.data
  } catch (error: any) {
    console.error('加载历史记录失败:', error)
    toast.error('加载失败')
  } finally {
    isLoadingHistory.value = false
  }
}

// 查看作业详情
const viewHomeworkDetail = (homeworkId: number) => {
  // TODO: 跳转到详情页面或显示详情弹窗
  console.log('查看详情:', homeworkId)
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

// 获取状态文本
const getStatusText = (status: string) => {
  const statusMap: Record<string, string> = {
    pending: '待批改',
    processing: '批改中',
    completed: '已完成',
    failed: '批改失败'
  }
  return statusMap[status] || status
}

// 初始化
onMounted(() => {
  loadHistory()
})
</script>
