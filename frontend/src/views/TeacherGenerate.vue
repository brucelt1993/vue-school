<template>
  <div class="container mx-auto px-4 py-8 max-w-4xl">
    <h1 class="text-3xl font-bold text-gray-800 mb-8">🤖 AI智能出题</h1>

    <div class="bg-white rounded-xl shadow-lg p-8">
      <form @submit.prevent="handleGenerate">
        <!-- 试卷标题 -->
        <div class="mb-6">
          <label class="block text-sm font-medium text-gray-700 mb-2">试卷标题*</label>
          <input
            v-model="form.title"
            type="text"
            required
            placeholder="例如：二年级加减法综合练习"
            class="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
          />
        </div>

        <!-- 试卷描述 -->
        <div class="mb-6">
          <label class="block text-sm font-medium text-gray-700 mb-2">试卷描述</label>
          <textarea
            v-model="form.description"
            rows="3"
            placeholder="可选，对试卷的简单说明"
            class="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
          ></textarea>
        </div>

        <!-- 年级选择 -->
        <div class="mb-6">
          <label class="block text-sm font-medium text-gray-700 mb-2">年级*</label>
          <select
            v-model="form.grade"
            required
            class="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
          >
            <option value="">请选择年级</option>
            <option value="一年级">一年级</option>
            <option value="二年级">二年级</option>
            <option value="三年级">三年级</option>
            <option value="四年级">四年级</option>
            <option value="五年级">五年级</option>
            <option value="六年级">六年级</option>
          </select>
        </div>

        <!-- 知识点 -->
        <div class="mb-6">
          <label class="block text-sm font-medium text-gray-700 mb-2">知识点*</label>
          <input
            v-model="form.knowledge_points"
            type="text"
            required
            placeholder="多个知识点用逗号分隔，例如：加法,减法,乘法口诀"
            class="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
          />
          <p class="mt-2 text-sm text-gray-500">提示：知识点越具体，生成的试卷越精准</p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-3 gap-6 mb-6">
          <!-- 题目数量 -->
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-2">题目数量*</label>
            <input
              v-model.number="form.total_questions"
              type="number"
              min="5"
              max="50"
              required
              class="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            />
          </div>

          <!-- 总分 -->
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-2">总分*</label>
            <input
              v-model.number="form.total_score"
              type="number"
              min="50"
              max="200"
              required
              class="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            />
          </div>

          <!-- 整体难度 -->
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-2">整体难度*</label>
            <select
              v-model="form.difficulty"
              required
              class="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            >
              <option value="easy">简单</option>
              <option value="medium">中等</option>
              <option value="hard">困难</option>
            </select>
          </div>
        </div>

        <!-- 难度分布 -->
        <div class="mb-6 p-4 bg-gray-50 dark:bg-gray-700 rounded-lg border-2 transition-colors" :class="distributionTotal !== 100 ? 'border-red-300' : 'border-transparent'">
          <label class="block text-sm font-medium text-gray-700 dark:text-gray-200 mb-3">难度分布（总和=100%）</label>
          <div class="grid grid-cols-3 gap-4">
            <div>
              <label class="block text-xs text-gray-600 dark:text-gray-300 mb-1">简单题</label>
              <div class="flex items-center gap-2">
                <input
                  v-model.number="form.difficulty_distribution.easy"
                  type="number"
                  min="0"
                  max="100"
                  class="w-full px-3 py-2 border border-gray-300 dark:border-gray-600 dark:bg-gray-600 dark:text-white rounded-lg focus:ring-2 focus:ring-green-500 focus:border-transparent"
                />
                <span class="text-gray-600 dark:text-gray-300">%</span>
              </div>
            </div>
            <div>
              <label class="block text-xs text-gray-600 dark:text-gray-300 mb-1">中等题</label>
              <div class="flex items-center gap-2">
                <input
                  v-model.number="form.difficulty_distribution.medium"
                  type="number"
                  min="0"
                  max="100"
                  class="w-full px-3 py-2 border border-gray-300 dark:border-gray-600 dark:bg-gray-600 dark:text-white rounded-lg focus:ring-2 focus:ring-yellow-500 focus:border-transparent"
                />
                <span class="text-gray-600 dark:text-gray-300">%</span>
              </div>
            </div>
            <div>
              <label class="block text-xs text-gray-600 dark:text-gray-300 mb-1">困难题</label>
              <div class="flex items-center gap-2">
                <input
                  v-model.number="form.difficulty_distribution.hard"
                  type="number"
                  min="0"
                  max="100"
                  class="w-full px-3 py-2 border border-gray-300 dark:border-gray-600 dark:bg-gray-600 dark:text-white rounded-lg focus:ring-2 focus:ring-red-500 focus:border-transparent"
                />
                <span class="text-gray-600 dark:text-gray-300">%</span>
              </div>
            </div>
          </div>
          <div class="mt-3 p-3 rounded-lg transition-colors" :class="distributionTotal === 100 ? 'bg-green-50 border border-green-200 dark:bg-green-900 dark:border-green-700' : 'bg-red-50 border border-red-200 dark:bg-red-900 dark:border-red-700'">
            <p class="text-sm flex items-center gap-2" :class="distributionTotal === 100 ? 'text-green-700 dark:text-green-300' : 'text-red-700 dark:text-red-300'">
              <span v-if="distributionTotal === 100">✓</span>
              <span v-else>⚠️</span>
              <span class="font-medium">当前总和: {{ distributionTotal }}%</span>
              <span v-if="distributionTotal !== 100">（需要等于100%）</span>
              <span v-else>（完美！）</span>
            </p>
          </div>
        </div>

        <!-- 提交按钮 -->
        <div class="flex gap-4">
          <button
            type="submit"
            :disabled="isGenerating || distributionTotal !== 100"
            class="flex-1 py-3 bg-gradient-to-r from-blue-500 to-purple-500 text-white font-semibold rounded-lg hover:from-blue-600 hover:to-purple-600 disabled:opacity-50 disabled:cursor-not-allowed transition"
          >
            <span v-if="!isGenerating">🚀 开始生成试卷</span>
            <span v-else class="flex items-center justify-center">
              <svg class="animate-spin h-5 w-5 mr-2" fill="none" viewBox="0 0 24 24">
                <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
                <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
              </svg>
              AI正在生成中...
            </span>
          </button>
          <button
            type="button"
            @click="$router.push('/teacher')"
            class="px-6 py-3 bg-gray-500 text-white font-semibold rounded-lg hover:bg-gray-600 transition"
          >
            取消
          </button>
        </div>
      </form>

      <!-- AI提示 -->
      <div v-if="isGenerating" class="mt-6 p-4 bg-blue-50 border-l-4 border-blue-500 rounded">
        <p class="text-sm text-gray-700">
          💡 AI正在根据您的要求生成试卷，这可能需要30-60秒，请耐心等待...
        </p>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue'
import { useRouter } from 'vue-router'
import { generatePaper, type GeneratePaperRequest } from '@/api/teacher'
import { useToast } from '@/composables/useToast'

const toast = useToast()
const router = useRouter()

const isGenerating = ref(false)

const form = ref<GeneratePaperRequest>({
  title: '',
  description: '',
  knowledge_points: '',
  grade: '',
  total_questions: 20,
  total_score: 100,
  difficulty: 'medium',
  difficulty_distribution: {
    easy: 30,
    medium: 50,
    hard: 20
  }
})

// 计算难度分布总和
const distributionTotal = computed(() => {
  return form.value.difficulty_distribution.easy +
         form.value.difficulty_distribution.medium +
         form.value.difficulty_distribution.hard
})

// 生成试卷
const handleGenerate = async () => {
  if (distributionTotal.value !== 100) {
    toast.error('难度分布总和必须等于100%')
    return
  }

  try {
    isGenerating.value = true

    const response = await generatePaper(form.value)
    const paper = response.data

    toast.success('试卷生成成功！')

    // 跳转到试卷详情页
    router.push(`/teacher/papers/${paper.id}`)

  } catch (error: any) {
    toast.error(error.response?.data?.detail || '生成失败，请重试')
  } finally {
    isGenerating.value = false
  }
}
</script>
