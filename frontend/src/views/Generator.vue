<template>
  <div class="min-h-screen bg-gray-50 dark:bg-gray-900 py-8 transition-colors duration-200">
    <div class="container mx-auto px-4 max-w-6xl">
      <!-- 页面标题 -->
      <div class="mb-8">
        <h1 class="text-4xl font-bold text-gray-900 dark:text-white">题目生成器</h1>
        <p class="text-gray-600 dark:text-gray-400 mt-2">选择配置快速生成数学练习题</p>
      </div>

      <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <!-- 左侧配置表单 -->
        <div class="lg:col-span-1">
          <div class="bg-white dark:bg-gray-800 rounded-lg shadow-md p-6 sticky top-6">
            <h2 class="text-xl font-semibold mb-6 text-gray-800 dark:text-white">生成配置</h2>

            <form @submit.prevent="handleGenerate" class="space-y-5">
              <!-- 年级选择 -->
              <div>
                <label class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                  <span class="flex items-center">
                    <svg class="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 6.253v13m0-13C10.832 5.477 9.246 5 7.5 5S4.168 5.477 3 6.253v13C4.168 18.477 5.754 18 7.5 18s3.332.477 4.5 1.253m0-13C13.168 5.477 14.754 5 16.5 5c1.747 0 3.332.477 4.5 1.253v13C19.832 18.477 18.247 18 16.5 18c-1.746 0-3.332.477-4.5 1.253" />
                    </svg>
                    年级
                  </span>
                </label>
                <select
                  v-model="config.grade"
                  class="w-full border border-gray-300 dark:border-gray-600 dark:bg-gray-700 dark:text-white rounded-lg px-4 py-2.5 focus:ring-2 focus:ring-blue-500 focus:border-transparent transition"
                >
                  <option value="grade1">📚 一年级</option>
                  <option value="grade2">📖 二年级</option>
                  <option value="grade3">📗 三年级</option>
                  <option value="grade4">📘 四年级</option>
                  <option value="grade5">📙 五年级</option>
                  <option value="grade6">📕 六年级</option>
                </select>
              </div>

              <!-- 运算类型 -->
              <div>
                <label class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                  <span class="flex items-center">
                    <svg class="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 7h6m0 10v-3m-3 3h.01M9 17h.01M9 14h.01M12 14h.01M15 11h.01M12 11h.01M9 11h.01M7 21h10a2 2 0 002-2V5a2 2 0 00-2-2H7a2 2 0 00-2 2v14a2 2 0 002 2z" />
                    </svg>
                    运算类型
                  </span>
                </label>
                <select
                  v-model="config.operation_type"
                  :disabled="config.special_practice !== 'none'"
                  class="w-full border border-gray-300 dark:border-gray-600 dark:bg-gray-700 dark:text-white rounded-lg px-4 py-2.5 focus:ring-2 focus:ring-blue-500 focus:border-transparent transition disabled:opacity-50 disabled:cursor-not-allowed"
                >
                  <option value="addition">➕ 加法</option>
                  <option value="subtraction">➖ 减法</option>
                  <option value="addition_subtraction">🔄 加减混合</option>
                  <option value="multiplication">✖️ 乘法</option>
                  <option value="division">➗ 除法</option>
                  <option value="multiplication_division">✖️➗ 乘除混合</option>
                  <option value="mixed">🎲 四则混合运算</option>
                  <option value="continuous_addition">➕➕ 连加</option>
                  <option value="continuous_subtraction">➖➖ 连减</option>
                </select>
                <p v-if="config.special_practice !== 'none'" class="text-xs text-gray-500 dark:text-gray-400 mt-1">
                  已选择专项练习，运算类型已禁用
                </p>
              </div>

              <!-- 专项练习 -->
              <div>
                <label class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                  <span class="flex items-center">
                    <svg class="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
                    </svg>
                    专项练习
                  </span>
                </label>
                <select
                  v-model="config.special_practice"
                  class="w-full border border-gray-300 dark:border-gray-600 dark:bg-gray-700 dark:text-white rounded-lg px-4 py-2.5 focus:ring-2 focus:ring-blue-500 focus:border-transparent transition"
                >
                  <option
                    v-for="practice in availablePractices"
                    :key="practice.value"
                    :value="practice.value"
                  >
                    {{ practice.label }}
                  </option>
                </select>
                <p v-if="config.special_practice === 'none'" class="text-xs text-gray-500 dark:text-gray-400 mt-1">
                  选择专项练习后，运算类型将被禁用
                </p>
                <p v-else class="text-xs text-blue-500 dark:text-blue-400 mt-1">
                  已选择专项练习，运算类型已禁用
                </p>
              </div>

              <!-- 数值范围 -->
              <div>
                <label class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                  <span class="flex items-center">
                    <svg class="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 12l3-3 3 3 4-4M8 21l4-4 4 4M3 4h18M4 4h16v12a1 1 0 01-1 1H5a1 1 0 01-1-1V4z" />
                    </svg>
                    数值范围
                  </span>
                </label>
                <select
                  v-model="config.number_range"
                  class="w-full border border-gray-300 dark:border-gray-600 dark:bg-gray-700 dark:text-white rounded-lg px-4 py-2.5 focus:ring-2 focus:ring-blue-500 focus:border-transparent transition"
                >
                  <option value="within5">5以内</option>
                  <option value="within10">10以内</option>
                  <option value="within20">20以内</option>
                  <option value="within50">50以内</option>
                  <option value="within100">100以内</option>
                  <option value="within1000">1000以内</option>
                </select>
              </div>

              <!-- 题目数量 -->
              <div>
                <label class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                  <span class="flex items-center">
                    <svg class="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 11H5m14 0a2 2 0 012 2v6a2 2 0 01-2 2H5a2 2 0 01-2-2v-6a2 2 0 012-2m14 0V9a2 2 0 00-2-2M5 11V9a2 2 0 012-2m0 0V5a2 2 0 012-2h6a2 2 0 012 2v2M7 7h10" />
                    </svg>
                    题目数量
                  </span>
                </label>
                <select
                  v-model.number="config.total_questions"
                  class="w-full border border-gray-300 dark:border-gray-600 dark:bg-gray-700 dark:text-white rounded-lg px-4 py-2.5 focus:ring-2 focus:ring-blue-500 focus:border-transparent transition"
                >
                  <option :value="20">20题</option>
                  <option :value="30">30题</option>
                  <option :value="50">50题</option>
                  <option :value="60">60题</option>
                  <option :value="100">100题</option>
                  <option :value="200">200题</option>
                </select>
              </div>

              <!-- 难度配比 -->
              <div class="border-t border-gray-200 dark:border-gray-700 pt-4">
                <label class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-3">
                  <span class="flex items-center">
                    <svg class="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z" />
                    </svg>
                    难度配比（可选）
                  </span>
                </label>
                <div v-if="config.special_practice !== 'none'" class="text-sm text-gray-500 dark:text-gray-400 p-3 bg-gray-50 dark:bg-gray-700/50 rounded-lg">
                  专项练习模式下难度配比不可用
                </div>
                <div v-else class="space-y-2">
                  <div class="flex items-center gap-3">
                    <label class="text-sm text-green-600 dark:text-green-400 w-12">简单</label>
                    <input
                      v-model.number="difficultyRatio.easy"
                      type="range"
                      min="0"
                      max="100"
                      class="flex-1"
                    />
                    <span class="text-sm text-gray-600 dark:text-gray-400 w-12 text-right">{{ difficultyRatio.easy }}%</span>
                  </div>
                  <div class="flex items-center gap-3">
                    <label class="text-sm text-yellow-600 dark:text-yellow-400 w-12">中等</label>
                    <input
                      v-model.number="difficultyRatio.medium"
                      type="range"
                      min="0"
                      max="100"
                      class="flex-1"
                    />
                    <span class="text-sm text-gray-600 dark:text-gray-400 w-12 text-right">{{ difficultyRatio.medium }}%</span>
                  </div>
                  <div class="flex items-center gap-3">
                    <label class="text-sm text-red-600 dark:text-red-400 w-12">困难</label>
                    <input
                      v-model.number="difficultyRatio.hard"
                      type="range"
                      min="0"
                      max="100"
                      class="flex-1"
                    />
                    <span class="text-sm text-gray-600 dark:text-gray-400 w-12 text-right">{{ difficultyRatio.hard }}%</span>
                  </div>
                  <p class="text-xs text-gray-500 dark:text-gray-400 mt-2">
                    总计：{{ totalRatio }}%
                    <span v-if="totalRatio !== 100" class="text-red-500">（应为100%）</span>
                  </p>
                </div>
              </div>

              <!-- 生成按钮 -->
              <button
                type="submit"
                class="w-full bg-gradient-to-r from-blue-500 to-blue-600 text-white py-3 rounded-lg hover:from-blue-600 hover:to-blue-700 transition-all duration-200 font-medium shadow-md hover:shadow-lg disabled:opacity-50 disabled:cursor-not-allowed flex items-center justify-center"
                :disabled="loading || totalRatio !== 100"
              >
                <svg v-if="loading" class="animate-spin -ml-1 mr-3 h-5 w-5 text-white" fill="none" viewBox="0 0 24 24">
                  <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
                  <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
                </svg>
                {{ loading ? '生成中...' : '🎯 生成题目' }}
              </button>
            </form>
          </div>
        </div>

        <!-- 右侧题目展示 -->
        <div class="lg:col-span-2">
          <!-- 错误提示 -->
          <div v-if="error" class="bg-red-50 dark:bg-red-900/20 border border-red-200 dark:border-red-800 rounded-lg p-4 mb-6 flex items-start">
            <svg class="w-5 h-5 text-red-500 mr-3 mt-0.5 flex-shrink-0" fill="currentColor" viewBox="0 0 20 20">
              <path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM8.707 7.293a1 1 0 00-1.414 1.414L8.586 10l-1.293 1.293a1 1 0 101.414 1.414L10 11.414l1.293 1.293a1 1 0 001.414-1.414L11.414 10l1.293-1.293a1 1 0 00-1.414-1.414L10 8.586 8.707 7.293z" clip-rule="evenodd" />
            </svg>
            <div>
              <h3 class="text-red-800 dark:text-red-400 font-medium">生成失败</h3>
              <p class="text-red-600 dark:text-red-500 text-sm mt-1">{{ error }}</p>
            </div>
          </div>

          <!-- 空状态 -->
          <div v-if="!loading && questions.length === 0 && !error" class="bg-white dark:bg-gray-800 rounded-lg shadow-md p-12 text-center">
            <svg class="w-20 h-20 mx-auto text-gray-300 dark:text-gray-600 mb-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
            </svg>
            <h3 class="text-xl font-medium text-gray-700 dark:text-gray-300 mb-2">还没有生成题目</h3>
            <p class="text-gray-500 dark:text-gray-400">请在左侧配置后点击"生成题目"按钮</p>
          </div>

          <!-- 题目列表 -->
          <div v-if="questions.length > 0" class="space-y-6">
            <!-- 统计信息和操作按钮 -->
            <div class="bg-white dark:bg-gray-800 rounded-lg shadow-md p-6">
              <div class="flex items-center justify-between mb-4 flex-wrap gap-3">
                <h2 class="text-2xl font-bold text-gray-900 dark:text-white">已生成 {{ questions.length }} 道题</h2>
                <div class="flex gap-2 flex-wrap">
                  <button
                    @click="copyAllQuestions"
                    class="bg-purple-500 text-white px-4 py-2 rounded-lg hover:bg-purple-600 transition-colors duration-200 font-medium shadow-md hover:shadow-lg flex items-center text-sm"
                  >
                    <svg class="w-4 h-4 mr-1.5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 16H6a2 2 0 01-2-2V6a2 2 0 012-2h8a2 2 0 012 2v2m-6 12h8a2 2 0 002-2v-8a2 2 0 00-2-2h-8a2 2 0 00-2 2v8a2 2 0 002 2z" />
                    </svg>
                    复制题目
                  </button>
                  <button
                    @click="handlePrint"
                    class="bg-indigo-500 text-white px-4 py-2 rounded-lg hover:bg-indigo-600 transition-colors duration-200 font-medium shadow-md hover:shadow-lg flex items-center text-sm"
                  >
                    <svg class="w-4 h-4 mr-1.5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 17h2a2 2 0 002-2v-4a2 2 0 00-2-2H5a2 2 0 00-2 2v4a2 2 0 002 2h2m2 4h6a2 2 0 002-2v-4a2 2 0 00-2-2H9a2 2 0 00-2 2v4a2 2 0 002 2zm8-12V5a2 2 0 00-2-2H9a2 2 0 00-2 2v4h10z" />
                    </svg>
                    打印
                  </button>
                  <button
                    @click="handleExportPDF"
                    class="bg-green-500 text-white px-4 py-2 rounded-lg hover:bg-green-600 transition-colors duration-200 font-medium shadow-md hover:shadow-lg flex items-center text-sm"
                  >
                    <svg class="w-4 h-4 mr-1.5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 10v6m0 0l-3-3m3 3l3-3m2 8H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
                    </svg>
                    导出PDF
                  </button>
                  <button
                    @click="handleGenerate"
                    class="bg-blue-500 text-white px-4 py-2 rounded-lg hover:bg-blue-600 transition-colors duration-200 font-medium shadow-md hover:shadow-lg text-sm"
                  >
                    🔄 重新生成
                  </button>
                </div>
              </div>

              <!-- 难度统计 -->
              <div class="grid grid-cols-3 gap-4 mt-4">
                <div class="bg-green-50 dark:bg-green-900/20 rounded-lg p-3 text-center">
                  <div class="text-2xl font-bold text-green-600 dark:text-green-400">{{ difficultyStats.easy }}</div>
                  <div class="text-sm text-gray-600 dark:text-gray-400">简单</div>
                </div>
                <div class="bg-yellow-50 dark:bg-yellow-900/20 rounded-lg p-3 text-center">
                  <div class="text-2xl font-bold text-yellow-600 dark:text-yellow-400">{{ difficultyStats.medium }}</div>
                  <div class="text-sm text-gray-600 dark:text-gray-400">中等</div>
                </div>
                <div class="bg-red-50 dark:bg-red-900/20 rounded-lg p-3 text-center">
                  <div class="text-2xl font-bold text-red-600 dark:text-red-400">{{ difficultyStats.hard }}</div>
                  <div class="text-sm text-gray-600 dark:text-gray-400">困难</div>
                </div>
              </div>
            </div>

            <!-- 题目网格 -->
            <div id="printable-area" class="bg-white dark:bg-gray-800 rounded-lg shadow-md p-6">
              <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
                <div
                  v-for="q in questions"
                  :key="q.index"
                  @click="toggleAnswer(q.index)"
                  class="border-2 border-gray-200 dark:border-gray-700 rounded-lg p-4 hover:border-blue-400 dark:hover:border-blue-500 hover:shadow-md transition-all duration-200 cursor-pointer"
                  :class="getDifficultyClass(q.difficulty)"
                >
                  <div class="flex items-start justify-between mb-2">
                    <span class="text-xs font-medium text-gray-500 dark:text-gray-400 bg-gray-100 dark:bg-gray-700 px-2 py-1 rounded">
                      第 {{ q.index }} 题
                    </span>
                    <div class="flex gap-1">
                      <span
                        class="text-xs font-medium px-2 py-1 rounded"
                        :class="getDifficultyBadgeClass(q.difficulty)"
                      >
                        {{ getDifficultyText(q.difficulty) }}
                      </span>
                      <button
                        @click.stop="regenerateQuestion(q.index)"
                        class="text-xs text-gray-500 hover:text-blue-600 dark:text-gray-400 dark:hover:text-blue-400 p-1"
                        title="重新生成此题"
                      >
                        🔄
                      </button>
                    </div>
                  </div>
                  <div class="text-lg font-semibold text-gray-800 dark:text-gray-200 font-mono">
                    {{ q.content }} = <span v-if="showAnswers[q.index]" class="text-blue-600 dark:text-blue-400">{{ q.answer }}</span><span v-else>?</span>
                  </div>
                  <div class="text-xs text-gray-400 dark:text-gray-500 mt-2">
                    点击查看答案
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, watch } from 'vue'
import { generateQuestions, exportPDF, getGradePractices, type QuestionConfig, type Question } from '../api/question'

// 专项练习选项
interface PracticeOption {
  value: string
  label: string
}

const availablePractices = ref<PracticeOption[]>([
  { value: 'none', label: '无专项' }
])

const loading = ref(false)
const error = ref('')

// 从localStorage加载配置
const loadConfig = (): QuestionConfig => {
  const saved = localStorage.getItem('generator_config')
  if (saved) {
    try {
      return JSON.parse(saved)
    } catch {
      // 忽略解析错误
    }
  }
  return {
    grade: 'grade1',
    operation_type: 'addition',
    number_range: 'within20',
    total_questions: 20,
    special_practice: 'none'
  }
}

const config = ref<QuestionConfig>(loadConfig())

// 难度配比
const difficultyRatio = ref({
  easy: 50,
  medium: 40,
  hard: 10
})

const totalRatio = computed(() => {
  return difficultyRatio.value.easy + difficultyRatio.value.medium + difficultyRatio.value.hard
})

const questions = ref<Question[]>([])
const showAnswers = ref<Record<number, boolean>>({})

// 加载指定年级的专项练习选项
const loadGradePractices = async (grade: string) => {
  try {
    const res = await getGradePractices(grade)
    const practices = res.data.data.practices || []
    // 始终保留"无专项"选项
    availablePractices.value = [
      { value: 'none', label: '无专项' },
      ...practices
    ]

    // 如果当前选择的专项练习不在新列表中,重置为none
    const currentPractice = config.value.special_practice || 'none'
    const isAvailable = availablePractices.value.some(p => p.value === currentPractice)
    if (!isAvailable) {
      config.value.special_practice = 'none'
    }
  } catch (err) {
    console.error('加载专项练习失败:', err)
    // 失败时保持默认的"无专项"选项
    availablePractices.value = [{ value: 'none', label: '无专项' }]
  }
}

// 监听年级变化,自动加载对应的专项练习
watch(() => config.value.grade, (newGrade) => {
  loadGradePractices(newGrade)
}, { immediate: true })

// 保存配置到localStorage
watch(config, (newConfig) => {
  localStorage.setItem('generator_config', JSON.stringify(newConfig))
}, { deep: true })

// 难度统计
const difficultyStats = computed(() => {
  const stats = { easy: 0, medium: 0, hard: 0 }
  questions.value.forEach(q => {
    if (q.difficulty === 'easy') stats.easy++
    else if (q.difficulty === 'medium') stats.medium++
    else if (q.difficulty === 'hard') stats.hard++
  })
  return stats
})

// 生成题目
const handleGenerate = async () => {
  loading.value = true
  error.value = ''

  try {
    const res = await generateQuestions(config.value)
    questions.value = res.data.data.questions
    showAnswers.value = {}
  } catch (err: any) {
    error.value = err.response?.data?.detail || err.message || '生成失败,请稍后重试'
    questions.value = []
  } finally {
    loading.value = false
  }
}

// 切换答案显示
const toggleAnswer = (index: number) => {
  showAnswers.value[index] = !showAnswers.value[index]
}

// 重新生成单题
const regenerateQuestion = async (index: number) => {
  try {
    const res = await generateQuestions({
      ...config.value,
      total_questions: 1
    })
    const newQuestion = res.data.data.questions[0]
    if (newQuestion) {
      newQuestion.index = index
      const idx = questions.value.findIndex(q => q.index === index)
      if (idx !== -1) {
        questions.value[idx] = newQuestion
      }
    }
  } catch (err: any) {
    console.error('重新生成失败:', err)
  }
}

// 复制所有题目
const copyAllQuestions = () => {
  const text = questions.value.map(q => `${q.index}. ${q.content} = ${q.answer}`).join('\n')
  navigator.clipboard.writeText(text).then(() => {
    alert('题目已复制到剪贴板！')
  }).catch(() => {
    alert('复制失败，请重试')
  })
}

// 打印
const handlePrint = () => {
  window.print()
}

// 导出PDF
const handleExportPDF = async () => {
  try {
    loading.value = true
    const res = await exportPDF(config.value)

    if (res.data && res.data.download_url) {
      const baseURL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api/v1'
      const downloadUrl = baseURL.replace('/api/v1', '') + res.data.download_url

      const link = document.createElement('a')
      link.href = downloadUrl
      link.download = res.data.filename
      document.body.appendChild(link)
      link.click()
      document.body.removeChild(link)

      alert('PDF已生成,正在下载...')
    } else {
      throw new Error('未返回下载链接')
    }
  } catch (err: any) {
    error.value = err.response?.data?.detail || err.message || '导出失败'
  } finally {
    loading.value = false
  }
}

// 难度样式
const getDifficultyClass = (difficulty?: string) => {
  switch (difficulty) {
    case 'easy': return 'bg-green-50 dark:bg-green-900/10'
    case 'medium': return 'bg-yellow-50 dark:bg-yellow-900/10'
    case 'hard': return 'bg-red-50 dark:bg-red-900/10'
    default: return 'bg-gray-50 dark:bg-gray-800'
  }
}

const getDifficultyBadgeClass = (difficulty?: string) => {
  switch (difficulty) {
    case 'easy': return 'bg-green-100 text-green-700 dark:bg-green-900/30 dark:text-green-400'
    case 'medium': return 'bg-yellow-100 text-yellow-700 dark:bg-yellow-900/30 dark:text-yellow-400'
    case 'hard': return 'bg-red-100 text-red-700 dark:bg-red-900/30 dark:text-red-400'
    default: return 'bg-gray-100 text-gray-700 dark:bg-gray-700 dark:text-gray-300'
  }
}

const getDifficultyText = (difficulty?: string) => {
  switch (difficulty) {
    case 'easy': return '简单'
    case 'medium': return '中等'
    case 'hard': return '困难'
    default: return '未知'
  }
}
</script>

<style scoped>
/* 打印样式 */
@media print {
  .bg-gray-50,
  .dark\:bg-gray-900 {
    background: white !important;
  }

  /* 隐藏不需要打印的元素 */
  button,
  .sticky,
  nav,
  header {
    display: none !important;
  }

  /* 打印区域样式 */
  #printable-area {
    box-shadow: none !important;
    border: none !important;
    padding: 0 !important;
  }

  /* 题目卡片打印样式 */
  #printable-area > div {
    page-break-inside: avoid;
  }

  /* 试卷样式 */
  @page {
    margin: 2cm;
  }

  body {
    font-size: 12pt;
  }
}
</style>
