<template>
  <div class="min-h-screen bg-gray-50">
    <!-- 练习配置阶段 -->
    <div v-if="stage === 'config'" class="container mx-auto px-4 py-8 max-w-2xl">
      <h1 class="text-4xl font-bold text-gray-900 mb-2">在线练习</h1>
      <p class="text-gray-600 mb-8">选择练习配置开始答题</p>

      <div class="bg-white rounded-lg shadow-md p-6">
        <form @submit.prevent="startPractice" class="space-y-5">
          <!-- 年级选择 -->
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-2">年级</label>
            <select v-model="config.grade" class="w-full border border-gray-300 rounded-lg px-4 py-2.5 focus:ring-2 focus:ring-blue-500 focus:border-transparent">
              <option value="kindergarten">🎨 幼儿园</option>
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
            <label class="block text-sm font-medium text-gray-700 mb-2">运算类型</label>
            <select v-model="config.operation_type"
                    :disabled="config.special_practice !== 'none'"
                    class="w-full border border-gray-300 rounded-lg px-4 py-2.5 focus:ring-2 focus:ring-blue-500 focus:border-transparent disabled:opacity-50 disabled:cursor-not-allowed">
              <option value="addition">➕ 加法</option>
              <option value="subtraction">➖ 减法</option>
              <option value="addition_subtraction">🔄 加减混合</option>
              <option value="multiplication">✖️ 乘法</option>
              <option value="division">➗ 除法</option>
            </select>
            <p v-if="config.special_practice !== 'none'" class="text-xs text-gray-500 mt-1">
              已选择专项练习，运算类型已禁用
            </p>
          </div>

          <!-- 专项练习 -->
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-2">专项练习</label>
            <select v-model="config.special_practice" class="w-full border border-gray-300 rounded-lg px-4 py-2.5 focus:ring-2 focus:ring-blue-500 focus:border-transparent">
              <option
                v-for="practice in availablePractices"
                :key="practice.value"
                :value="practice.value"
              >
                {{ practice.label }}
              </option>
            </select>
            <p v-if="config.special_practice === 'none'" class="text-xs text-gray-500 mt-1">
              选择专项练习后，运算类型将被禁用
            </p>
          </div>

          <!-- 数值范围 -->
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-2">数值范围</label>
            <select v-model="config.number_range" class="w-full border border-gray-300 rounded-lg px-4 py-2.5 focus:ring-2 focus:ring-blue-500 focus:border-transparent">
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
            <label class="block text-sm font-medium text-gray-700 mb-2">题目数量</label>
            <select v-model.number="config.total_questions" class="w-full border border-gray-300 rounded-lg px-4 py-2.5 focus:ring-2 focus:ring-blue-500 focus:border-transparent">
              <option :value="10">10题</option>
              <option :value="20">20题</option>
              <option :value="30">30题</option>
            </select>
          </div>

          <button
            type="submit"
            class="w-full bg-gradient-to-r from-blue-500 to-blue-600 text-white py-3 rounded-lg hover:from-blue-600 hover:to-blue-700 transition-all duration-200 font-medium shadow-md hover:shadow-lg"
            :disabled="loading"
          >
            {{ loading ? '生成中...' : '🚀 开始练习' }}
          </button>
        </form>
      </div>
    </div>

    <!-- 答题阶段 -->
    <div v-else-if="stage === 'practicing'" class="container mx-auto px-4 py-8">
      <!-- 顶部信息栏 -->
      <div class="bg-white rounded-lg shadow-md p-4 mb-6">
        <div class="flex items-center justify-between">
          <div class="flex items-center space-x-6">
            <div>
              <span class="text-sm text-gray-600">进度</span>
              <div class="text-2xl font-bold text-gray-900">{{ currentIndex + 1 }} / {{ questions.length }}</div>
            </div>
            <div>
              <span class="text-sm text-gray-600">正确</span>
              <div class="text-2xl font-bold text-green-600">{{ correctCount }}</div>
            </div>
            <div>
              <span class="text-sm text-gray-600">错误</span>
              <div class="text-2xl font-bold text-red-600">{{ wrongCount }}</div>
            </div>
          </div>
          <div>
            <span class="text-sm text-gray-600">用时</span>
            <div class="text-2xl font-bold text-blue-600">{{ formatTime(elapsedTime) }}</div>
          </div>
        </div>

        <!-- 进度条 -->
        <div class="mt-4 bg-gray-200 rounded-full h-2">
          <div
            class="bg-blue-500 h-2 rounded-full transition-all duration-300"
            :style="{ width: `${progress}%` }"
          ></div>
        </div>
      </div>

      <!-- 主体区域：左边答题，右边AI讲解 -->
      <div class="grid grid-cols-12 gap-6">
        <!-- 左侧：答题区域 -->
        <div :class="aiExplanation || loadingAI ? 'col-span-7' : 'col-span-12'">
          <!-- 题目卡片 -->
          <div class="bg-white rounded-lg shadow-lg p-8 mb-6">
            <div class="text-center mb-8">
              <div class="text-sm text-gray-500 mb-2">第 {{ currentIndex + 1 }} 题</div>
              <div class="text-5xl font-bold text-gray-900 mb-4 font-mono">
                {{ currentQuestion?.content }} = ?
              </div>
              <div class="inline-block px-3 py-1 rounded-full text-xs font-medium"
                   :class="getDifficultyBadgeClass(currentQuestion?.difficulty)">
                {{ getDifficultyText(currentQuestion?.difficulty) }}
              </div>
            </div>

            <!-- 答案输入 -->
            <div class="max-w-md mx-auto">
              <div class="relative">
                <input
                  ref="answerInput"
                  v-model="userAnswer"
                  type="text"
                  inputmode="decimal"
                  placeholder="请输入答案"
                  class="w-full text-center text-3xl font-bold border-2 rounded-lg px-6 py-4 focus:ring-2 focus:ring-blue-500 focus:border-transparent transition"
                  :class="answerInputClass"
                  :disabled="showResult"
                  @keyup.enter="submitAnswer"
                >
              </div>

              <!-- 答案反馈 -->
              <div v-if="showResult" class="mt-6">
                <div v-if="isCorrect" class="bg-green-50 border-2 border-green-200 rounded-lg p-4 text-center">
                  <div class="text-4xl mb-2">✓</div>
                  <div class="text-green-800 font-medium">回答正确!</div>
                </div>
                <div v-else class="bg-red-50 border-2 border-red-200 rounded-lg p-4">
                  <div class="text-center">
                    <div class="text-4xl mb-2">✗</div>
                    <div class="text-red-800 font-medium mb-2">回答错误</div>
                    <div class="text-gray-700">
                      正确答案: <span class="font-bold text-green-600">{{ correctAnswer }}</span>
                    </div>
                  </div>

                  <!-- AI讲解按钮 -->
                  <div class="mt-4 flex justify-center">
                    <button
                      v-if="!aiExplanation && !loadingAI"
                      @click="getAIExplanation"
                      class="px-4 py-2 bg-purple-500 text-white rounded-lg hover:bg-purple-600 transition flex items-center gap-2"
                    >
                      <span>🤖</span>
                      <span>AI讲解</span>
                    </button>
                  </div>

                  <!-- AI错误提示 -->
                  <div v-if="aiError" class="mt-4 bg-yellow-50 border border-yellow-200 rounded-lg p-3 text-sm text-yellow-800">
                    {{ aiError }}
                  </div>
                </div>
              </div>

              <!-- 操作按钮 -->
              <div class="mt-6 flex gap-3">
            <button
              v-if="!showResult"
              @click="submitAnswer"
              class="flex-1 bg-blue-500 text-white py-3 rounded-lg hover:bg-blue-600 transition font-medium"
              :disabled="!userAnswer.trim()"
            >
              提交答案
            </button>
            <button
              v-if="showResult && currentIndex < questions.length - 1"
              @click="nextQuestion"
              class="flex-1 bg-green-500 text-white py-3 rounded-lg hover:bg-green-600 transition font-medium"
            >
              下一题 →
            </button>
            <button
              v-if="showResult && currentIndex === questions.length - 1"
              @click="finishPractice"
              class="flex-1 bg-gradient-to-r from-green-500 to-green-600 text-white py-3 rounded-lg hover:from-green-600 hover:to-green-700 transition font-medium"
            >
              完成练习 🎉
            </button>
          </div>
        </div>

        <!-- 题目导航 -->
        <div class="bg-white rounded-lg shadow-md p-4">
          <div class="text-sm text-gray-600 mb-3">题目导航</div>
          <div class="grid grid-cols-10 gap-2">
            <button
              v-for="(_q, index) in questions"
              :key="index"
              @click="jumpToQuestion(index)"
              class="aspect-square rounded-lg text-sm font-medium transition-all"
              :class="getQuestionNavClass(index)"
            >
              {{ index + 1 }}
            </button>
          </div>
        </div>
      </div>

        <!-- 右侧：AI讲解面板 -->
        <div v-if="aiExplanation || loadingAI" class="col-span-5">
          <div class="bg-gradient-to-br from-purple-50 to-purple-100 rounded-lg shadow-lg p-6 sticky top-6">
            <div class="flex items-center gap-2 mb-4 text-purple-700 font-semibold text-lg">
              <span>🤖</span>
              <span>AI老师讲解</span>
            </div>

            <!-- 加载动画 -->
            <div v-if="loadingAI" class="flex items-center justify-center py-12">
              <div class="text-center">
                <div class="animate-spin rounded-full h-12 w-12 border-b-2 border-purple-600 mx-auto mb-4"></div>
                <div class="text-purple-700">AI老师正在认真思考...</div>
              </div>
            </div>

            <!-- AI讲解内容 -->
            <div v-else-if="aiExplanation" class="prose prose-purple max-w-none">
              <div class="bg-white rounded-lg p-4 shadow-sm markdown-content" v-html="renderedExplanation"></div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>

    <!-- 结果阶段 -->
    <div v-else-if="stage === 'result'" class="container mx-auto px-4 py-8 max-w-3xl">
      <div class="text-center mb-8">
        <div class="text-6xl mb-4">🎉</div>
        <h1 class="text-4xl font-bold text-gray-900 mb-2">练习完成!</h1>
        <p class="text-gray-600">恭喜你完成了所有题目</p>
      </div>

      <!-- 成绩卡片 -->
      <div class="bg-white rounded-lg shadow-lg p-8 mb-6">
        <div class="grid grid-cols-2 md:grid-cols-4 gap-6 mb-6">
          <div class="text-center">
            <div class="text-3xl font-bold text-gray-900">{{ questions.length }}</div>
            <div class="text-sm text-gray-600">总题数</div>
          </div>
          <div class="text-center">
            <div class="text-3xl font-bold text-green-600">{{ correctCount }}</div>
            <div class="text-sm text-gray-600">正确</div>
          </div>
          <div class="text-center">
            <div class="text-3xl font-bold text-red-600">{{ wrongCount }}</div>
            <div class="text-sm text-gray-600">错误</div>
          </div>
          <div class="text-center">
            <div class="text-3xl font-bold text-blue-600">{{ formatTime(totalTime) }}</div>
            <div class="text-sm text-gray-600">用时</div>
          </div>
        </div>

        <!-- 正确率圆环 -->
        <div class="text-center py-8">
          <div class="inline-block relative">
            <svg class="w-48 h-48" viewBox="0 0 200 200">
              <circle cx="100" cy="100" r="90" fill="none" stroke="#e5e7eb" stroke-width="20"/>
              <circle
                cx="100" cy="100" r="90" fill="none"
                :stroke="accuracyRate >= 80 ? '#10b981' : accuracyRate >= 60 ? '#f59e0b' : '#ef4444'"
                stroke-width="20"
                stroke-linecap="round"
                :stroke-dasharray="`${accuracyRate * 5.65} 565`"
                transform="rotate(-90 100 100)"
              />
            </svg>
            <div class="absolute inset-0 flex items-center justify-center">
              <div>
                <div class="text-5xl font-bold text-gray-900">{{ accuracyRate }}%</div>
                <div class="text-sm text-gray-600">正确率</div>
              </div>
            </div>
          </div>
        </div>

        <!-- 得分 -->
        <div class="text-center">
          <div class="text-5xl font-bold bg-gradient-to-r from-yellow-400 to-orange-500 bg-clip-text text-transparent">
            {{ score }} 分
          </div>
          <div class="text-gray-600 mt-2">{{ getScoreComment() }}</div>
        </div>
      </div>

      <!-- 错题回顾 -->
      <div v-if="wrongAnswers.length > 0" class="bg-white rounded-lg shadow-md p-6 mb-6">
        <h2 class="text-xl font-bold text-gray-900 mb-4">错题回顾 ({{ wrongAnswers.length }}题)</h2>
        <div class="space-y-3">
          <div
            v-for="(item, index) in wrongAnswers"
            :key="index"
            class="border border-red-200 rounded-lg p-4 bg-red-50"
          >
            <div class="flex items-center justify-between">
              <div class="font-mono text-lg">
                <span class="text-gray-700">{{ item.question.content }} = ?</span>
              </div>
              <div class="text-right">
                <div class="text-sm text-gray-600">你的答案: <span class="text-red-600 font-bold">{{ item.userAnswer }}</span></div>
                <div class="text-sm text-gray-600">正确答案: <span class="text-green-600 font-bold">{{ item.correctAnswer }}</span></div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- 操作按钮 -->
      <div class="flex gap-4">
        <button
          @click="restartPractice"
          class="flex-1 bg-blue-500 text-white py-3 rounded-lg hover:bg-blue-600 transition font-medium"
        >
          🔄 再做一次
        </button>
        <button
          @click="backToConfig"
          class="flex-1 bg-gray-500 text-white py-3 rounded-lg hover:bg-gray-600 transition font-medium"
        >
          返回配置
        </button>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, onUnmounted, watch } from 'vue'
import { marked } from 'marked'
import { generateQuestions, validateAnswer, getGradePractices, type QuestionConfig, type Question } from '../api/question'
import { savePracticeRecord, type AnswerRecord } from '../api/practice'
import { explainError } from '../api/ai'
import { useToast } from '../composables/useToast'

const { success, error } = useToast()

// 练习阶段
type Stage = 'config' | 'practicing' | 'result'
const stage = ref<Stage>('config')

// 专项练习选项类型
interface PracticeOption {
  value: string
  label: string
}

// 配置
const loading = ref(false)
const config = ref<QuestionConfig>({
  grade: 'grade1',
  operation_type: 'addition',
  number_range: 'within20',
  total_questions: 20,
  special_practice: 'none'
})

// 专项练习列表
const availablePractices = ref<PracticeOption[]>([
  { value: 'none', label: '无专项' }
])

// 题目数据
const questions = ref<Question[]>([])
const currentIndex = ref(0)
const currentQuestion = computed(() => questions.value[currentIndex.value])

// 答题数据
const userAnswer = ref('')
const showResult = ref(false)
const isCorrect = ref(false)
const correctAnswer = ref('')
const answerInput = ref<HTMLInputElement | null>(null)

// 统计数据
const correctCount = ref(0)
const wrongCount = ref(0)
const answeredQuestions = ref<Set<number>>(new Set())
const wrongAnswers = ref<Array<{
  question: Question
  userAnswer: string
  correctAnswer: string
}>>([])

// 答题详情记录(用于保存到后端)
const answerRecords = ref<Map<number, AnswerRecord>>(new Map())

// 计时器
const startTime = ref(0)
const elapsedTime = ref(0)
const totalTime = ref(0)
let timer: number | null = null

// 保存状态
const isSaving = ref(false)

// AI讲解相关
const loadingAI = ref(false)
const aiExplanation = ref('')
const aiError = ref('')
const useStreamMode = ref(true) // 是否使用流式输出

// Markdown渲染的AI讲解
const renderedExplanation = computed(() => {
  if (!aiExplanation.value) return ''
  return marked(aiExplanation.value)
})

// 计算属性
const progress = computed(() => {
  return questions.value.length > 0 ? (answeredQuestions.value.size / questions.value.length) * 100 : 0
})

const accuracyRate = computed(() => {
  const total = correctCount.value + wrongCount.value
  return total > 0 ? Math.round((correctCount.value / total) * 100) : 0
})

const score = computed(() => {
  return Math.round(accuracyRate.value)
})

const answerInputClass = computed(() => {
  if (!showResult.value) return 'border-gray-300'
  return isCorrect.value ? 'border-green-500 bg-green-50' : 'border-red-500 bg-red-50'
})

// 开始练习
const startPractice = async () => {
  loading.value = true
  try {
    console.log('开始生成题目，配置:', config.value)
    const res = await generateQuestions(config.value)
    console.log('题目生成响应:', res)

    if (!res || !res.data || !res.data.data || !res.data.data.questions) {
      console.error('响应数据格式错误:', res)
      throw new Error('响应数据格式错误')
    }

    questions.value = res.data.data.questions
    console.log('题目生成成功，共', questions.value.length, '题')
    stage.value = 'practicing'
    startTimer()
    focusInput()
  } catch (error: any) {
    console.error('生成题目失败:', error)
    console.error('错误详情:', error.response?.data || error.message)
    const errorMsg = error.response?.data?.detail || error.message || '未知错误'
    alert(`生成题目失败: ${errorMsg}\n请检查后端服务是否正常运行`)
  } finally {
    loading.value = false
  }
}

// 提交答案
const submitAnswer = async () => {
  if (!userAnswer.value.trim() || showResult.value || !currentQuestion.value) return

  try {
    const res = await validateAnswer(currentQuestion.value.content, userAnswer.value.trim())
    const result = res.data.data

    isCorrect.value = result.is_correct
    correctAnswer.value = result.correct_answer
    showResult.value = true

    // 统计
    if (result.is_correct) {
      correctCount.value++
    } else {
      wrongCount.value++
      wrongAnswers.value.push({
        question: currentQuestion.value,
        userAnswer: userAnswer.value.trim(),
        correctAnswer: result.correct_answer
      })
    }

    answeredQuestions.value.add(currentIndex.value)

    // 记录答题详情
    answerRecords.value.set(currentIndex.value, {
      question_index: currentIndex.value,
      question_content: currentQuestion.value.content,
      correct_answer: result.correct_answer,
      user_answer: userAnswer.value.trim(),
      is_correct: result.is_correct ? 1 : 2,
      time_spent: null
    })

  } catch (error) {
    console.error('验证答案失败:', error)
    alert('验证答案失败,请重试')
  }
}

// 下一题
const nextQuestion = () => {
  if (currentIndex.value < questions.value.length - 1) {
    currentIndex.value++
    resetQuestion()
  }
}

// 跳转到指定题目
const jumpToQuestion = (index: number) => {
  if (showResult.value) return
  currentIndex.value = index
  resetQuestion()
}

// 重置当前题目状态
const resetQuestion = () => {
  userAnswer.value = ''
  showResult.value = false
  isCorrect.value = false
  correctAnswer.value = ''
  aiExplanation.value = ''
  aiError.value = ''
  focusInput()
}

// 获取AI讲解
const getAIExplanation = async () => {
  if (!currentQuestion.value || !correctAnswer.value) return

  try {
    loadingAI.value = true
    aiError.value = ''
    aiExplanation.value = ''

    // 判断是否使用流式输出
    if (useStreamMode.value) {
      await getAIExplanationStream()
    } else {
      await getAIExplanationNormal()
    }
  } catch (err) {
    console.error('获取AI讲解失败:', err)
    aiError.value = 'AI服务请求失败，请稍后重试'
    loadingAI.value = false
  }
}

// 流式获取AI讲解
const getAIExplanationStream = async () => {
  try {
    const baseURL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api/v1'
    const response = await fetch(`${baseURL}/ai/explain-error-stream`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        question: currentQuestion.value!.content,
        user_answer: userAnswer.value.trim(),
        correct_answer: correctAnswer.value,
        grade: config.value.grade
      })
    })

    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`)
    }

    const reader = response.body?.getReader()
    const decoder = new TextDecoder()

    if (!reader) {
      throw new Error('无法获取响应流')
    }

    // 开始接收流式数据
    loadingAI.value = false
    let buffer = ''

    while (true) {
      const { done, value } = await reader.read()
      if (done) break

      buffer += decoder.decode(value, { stream: true })
      const lines = buffer.split('\n\n')
      buffer = lines.pop() || ''

      for (const line of lines) {
        if (line.startsWith('data: ')) {
          const data = line.slice(6)
          if (data === '[DONE]') {
            return
          }
          aiExplanation.value += data
        }
      }
    }
  } catch (err) {
    console.error('流式获取AI讲解失败:', err)
    aiError.value = 'AI服务请求失败，请稍后重试'
    loadingAI.value = false
  }
}

// 非流式获取AI讲解
const getAIExplanationNormal = async () => {
  try {
    const res = await explainError({
      question: currentQuestion.value!.content,
      user_answer: userAnswer.value.trim(),
      correct_answer: correctAnswer.value,
      grade: config.value.grade
    })

    if (res.data.success) {
      aiExplanation.value = res.data.explanation
    } else {
      aiError.value = res.data.error || 'AI服务暂时不可用'
    }
  } finally {
    loadingAI.value = false
  }
}

// 格式化AI讲解内容（已废弃，使用Markdown渲染）
const formatAIExplanation = (text: string) => {
  if (!text) return ''
  return text.replace(/\n/g, '<br>')
}

// 完成练习
const finishPractice = async () => {
  stopTimer()
  totalTime.value = elapsedTime.value

  // 保存练习记录到后端
  await savePractice()

  stage.value = 'result'
}

// 保存练习记录
const savePractice = async () => {
  if (isSaving.value) return

  try {
    isSaving.value = true

    // 准备答题记录数据
    const answers: AnswerRecord[] = Array.from(answerRecords.value.values())

    // 准备练习数据
    const practiceData = {
      mode: 'online',
      config: config.value,
      questions: questions.value.map(q => ({
        content: q.content,
        difficulty: q.difficulty
      })),
      answers: answers,
      total_questions: questions.value.length,
      correct_count: correctCount.value,
      wrong_count: wrongCount.value,
      score: score.value,
      time_spent: totalTime.value
    }

    const res = await savePracticeRecord(practiceData)

    if (res.data.code === 200) {
      success('练习记录已保存')
    }
  } catch (err) {
    console.error('保存练习记录失败:', err)
    error('练习记录保存失败')
  } finally {
    isSaving.value = false
  }
}

// 重新开始
const restartPractice = () => {
  currentIndex.value = 0
  correctCount.value = 0
  wrongCount.value = 0
  answeredQuestions.value.clear()
  wrongAnswers.value = []
  answerRecords.value.clear()
  resetQuestion()
  stage.value = 'practicing'
  startTimer()
}

// 返回配置
const backToConfig = () => {
  stage.value = 'config'
  questions.value = []
  currentIndex.value = 0
  correctCount.value = 0
  wrongCount.value = 0
  answeredQuestions.value.clear()
  wrongAnswers.value = []
  answerRecords.value.clear()
  elapsedTime.value = 0
  totalTime.value = 0
}

// 计时器
const startTimer = () => {
  startTime.value = Date.now()
  timer = window.setInterval(() => {
    elapsedTime.value = Math.floor((Date.now() - startTime.value) / 1000)
  }, 1000)
}

const stopTimer = () => {
  if (timer) {
    clearInterval(timer)
    timer = null
  }
}

// 格式化时间
const formatTime = (seconds: number) => {
  const mins = Math.floor(seconds / 60)
  const secs = seconds % 60
  return `${mins.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`
}

// 聚焦输入框
const focusInput = () => {
  setTimeout(() => {
    answerInput.value?.focus()
  }, 100)
}

// 题目导航样式
const getQuestionNavClass = (index: number) => {
  if (index === currentIndex.value) {
    return 'bg-blue-500 text-white border-2 border-blue-600'
  }
  if (answeredQuestions.value.has(index)) {
    return 'bg-green-100 text-green-700 border border-green-300'
  }
  return 'bg-gray-100 text-gray-600 border border-gray-300 hover:bg-gray-200'
}

// 难度样式
const getDifficultyBadgeClass = (difficulty?: string) => {
  switch (difficulty) {
    case 'easy': return 'bg-green-100 text-green-700'
    case 'medium': return 'bg-yellow-100 text-yellow-700'
    case 'hard': return 'bg-red-100 text-red-700'
    default: return 'bg-gray-100 text-gray-700'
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

// 得分评语
const getScoreComment = () => {
  if (score.value >= 95) return '完美!你太棒了! 🌟'
  if (score.value >= 85) return '优秀!继续保持! 🎉'
  if (score.value >= 70) return '不错!还有进步空间! 💪'
  if (score.value >= 60) return '及格了!继续努力! 📚'
  return '加油!多多练习! 🔥'
}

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

// 初始化
onMounted(() => {
  loadGradePractices(config.value.grade)
})

// 清理
onUnmounted(() => {
  stopTimer()
})

// 监听年级变化
watch(() => config.value.grade, (newGrade) => {
  loadGradePractices(newGrade)
}, { immediate: true })
</script>

<style scoped>
/* Markdown内容样式 */
.markdown-content :deep(h1),
.markdown-content :deep(h2),
.markdown-content :deep(h3) {
  font-weight: 600;
  margin-top: 1em;
  margin-bottom: 0.5em;
  color: #374151;
}

.markdown-content :deep(p) {
  margin-bottom: 0.75em;
  line-height: 1.6;
  color: #4b5563;
}

.markdown-content :deep(ul),
.markdown-content :deep(ol) {
  margin-left: 1.5em;
  margin-bottom: 0.75em;
}

.markdown-content :deep(li) {
  margin-bottom: 0.25em;
  line-height: 1.6;
}

.markdown-content :deep(strong) {
  font-weight: 600;
  color: #1f2937;
}

.markdown-content :deep(em) {
  font-style: italic;
}

.markdown-content :deep(code) {
  background-color: #f3f4f6;
  padding: 0.125rem 0.25rem;
  border-radius: 0.25rem;
  font-family: monospace;
  font-size: 0.875em;
}

.markdown-content :deep(pre) {
  background-color: #f3f4f6;
  padding: 1rem;
  border-radius: 0.5rem;
  overflow-x: auto;
  margin-bottom: 1em;
}

.markdown-content :deep(pre code) {
  background-color: transparent;
  padding: 0;
}

.markdown-content :deep(blockquote) {
  border-left: 4px solid #9333ea;
  padding-left: 1rem;
  margin-left: 0;
  margin-bottom: 1em;
  color: #6b7280;
  font-style: italic;
}
</style>