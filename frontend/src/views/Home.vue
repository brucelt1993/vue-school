<template>
  <div class="min-h-screen bg-gradient-to-b from-blue-50 to-white dark:from-gray-900 dark:to-gray-800 transition-colors duration-300">
    <!-- 顶部导航栏 -->
    <nav class="bg-white dark:bg-gray-800 shadow-sm border-b dark:border-gray-700 transition-colors">
      <div class="container mx-auto px-4 py-4">
        <div class="flex items-center justify-between">
          <div class="text-xl font-bold text-gray-900 dark:text-white">
            🧮 数学练习
          </div>

          <div class="flex items-center gap-4">
            <!-- 主题切换 -->
            <ThemeToggle />

            <!-- 用户信息 -->
            <div v-if="authStore.isAuthenticated" class="flex items-center gap-2 sm:gap-3">
              <router-link
                to="/user"
                class="flex items-center gap-2 px-2 sm:px-3 py-2 rounded-lg hover:bg-gray-100 dark:hover:bg-gray-700 transition-colors"
              >
                <div class="w-8 h-8 bg-blue-500 rounded-full flex items-center justify-center text-white font-medium">
                  {{ authStore.user?.username?.charAt(0).toUpperCase() }}
                </div>
                <span class="hidden sm:inline text-gray-700 dark:text-gray-200">{{ authStore.user?.nickname || authStore.user?.username }}</span>
              </router-link>

              <button
                @click="handleLogout"
                class="text-sm sm:text-base text-gray-600 dark:text-gray-300 hover:text-red-600 dark:hover:text-red-400 transition-colors"
              >
                登出
              </button>
            </div>

            <!-- 未登录状态 -->
            <div v-else class="flex items-center gap-2">
              <router-link
                to="/login"
                class="px-4 py-2 text-gray-700 dark:text-gray-200 hover:bg-gray-100 dark:hover:bg-gray-700 rounded-lg transition-colors"
              >
                登录
              </router-link>
              <router-link
                to="/register"
                class="px-4 py-2 bg-blue-500 text-white rounded-lg hover:bg-blue-600 transition-colors"
              >
                注册
              </router-link>
            </div>
          </div>
        </div>
      </div>
    </nav>

    <div class="container mx-auto px-4 sm:px-6 py-8 sm:py-12 md:py-16">
      <div class="text-center mb-8 sm:mb-10 md:mb-12 animate-fade-in">
        <h1 class="text-3xl sm:text-4xl md:text-5xl font-bold text-gray-900 dark:text-white mb-3 md:mb-4">
          数学练习生成器
        </h1>
        <p class="text-base sm:text-lg md:text-xl text-gray-600 dark:text-gray-300">
          智能生成 · 在线练习 · 进度追踪
        </p>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 max-w-6xl mx-auto">
        <div data-guide="generator" class="bg-white dark:bg-gray-800 rounded-lg shadow-md p-6 hover:shadow-lg transition-all duration-300 transform hover:-translate-y-1 animate-slide-up">
          <div class="w-12 h-12 bg-blue-100 dark:bg-blue-900 rounded-lg flex items-center justify-center mb-4">
            <FileText :size="28" class="text-blue-600 dark:text-blue-300" />
          </div>
          <h3 class="text-xl font-semibold mb-2 text-gray-900 dark:text-white">题目生成</h3>
          <p class="text-gray-600 dark:text-gray-300 mb-4">快速生成各种难度的练习题</p>
          <router-link
            to="/generator"
            class="inline-block bg-blue-500 text-white px-4 py-2 rounded hover:bg-blue-600 transition-colors"
          >
            开始生成
          </router-link>
        </div>

        <div data-guide="practice" class="bg-white dark:bg-gray-800 rounded-lg shadow-md p-6 hover:shadow-lg transition-all duration-300 transform hover:-translate-y-1 animate-slide-up" style="animation-delay: 0.1s">
          <div class="w-12 h-12 bg-green-100 dark:bg-green-900 rounded-lg flex items-center justify-center mb-4">
            <PenTool :size="28" class="text-green-600 dark:text-green-300" />
          </div>
          <h3 class="text-xl font-semibold mb-2 text-gray-900 dark:text-white">在线练习</h3>
          <p class="text-gray-600 dark:text-gray-300 mb-4">在线答题，即时反馈</p>
          <router-link
            to="/practice"
            class="inline-block bg-green-500 text-white px-4 py-2 rounded hover:bg-green-600 transition-colors"
          >
            开始练习
          </router-link>
        </div>

        <div data-guide="wrong-book" class="bg-white dark:bg-gray-800 rounded-lg shadow-md p-6 hover:shadow-lg transition-all duration-300 transform hover:-translate-y-1 animate-slide-up" style="animation-delay: 0.2s">
          <div class="w-12 h-12 bg-red-100 dark:bg-red-900 rounded-lg flex items-center justify-center mb-4">
            <BookOpen :size="28" class="text-red-600 dark:text-red-300" />
          </div>
          <h3 class="text-xl font-semibold mb-2 text-gray-900 dark:text-white">错题本</h3>
          <p class="text-gray-600 dark:text-gray-300 mb-4">回顾错题，巩固知识</p>
          <router-link
            to="/wrong-book"
            class="inline-block bg-red-500 text-white px-4 py-2 rounded hover:bg-red-600 transition-colors"
          >
            查看错题
          </router-link>
        </div>

        <div data-guide="progress" class="bg-white dark:bg-gray-800 rounded-lg shadow-md p-6 hover:shadow-lg transition-all duration-300 transform hover:-translate-y-1 animate-slide-up" style="animation-delay: 0.3s">
          <div class="w-12 h-12 bg-purple-100 dark:bg-purple-900 rounded-lg flex items-center justify-center mb-4">
            <TrendingUp :size="28" class="text-purple-600 dark:text-purple-300" />
          </div>
          <h3 class="text-xl font-semibold mb-2 text-gray-900 dark:text-white">学习进度</h3>
          <p class="text-gray-600 dark:text-gray-300 mb-4">查看学习数据和进步趋势</p>
          <router-link
            to="/progress"
            class="inline-block bg-purple-500 text-white px-4 py-2 rounded hover:bg-purple-600 transition-colors"
          >
            查看进度
          </router-link>
        </div>

        <div class="bg-white dark:bg-gray-800 rounded-lg shadow-md p-6 hover:shadow-lg transition-all duration-300 transform hover:-translate-y-1 animate-slide-up" style="animation-delay: 0.4s">
          <div class="w-12 h-12 bg-orange-100 dark:bg-orange-900 rounded-lg flex items-center justify-center mb-4">
            <FileSpreadsheet :size="28" class="text-orange-600 dark:text-orange-300" />
          </div>
          <h3 class="text-xl font-semibold mb-2 text-gray-900 dark:text-white">试卷生成</h3>
          <p class="text-gray-600 dark:text-gray-300 mb-4">生成A4格式的数学试卷</p>
          <router-link
            to="/exam-generator"
            class="inline-block bg-orange-500 text-white px-4 py-2 rounded hover:bg-orange-600 transition-colors"
          >
            生成试卷
          </router-link>
        </div>

        <div class="bg-white dark:bg-gray-800 rounded-lg shadow-md p-6 hover:shadow-lg transition-all duration-300 transform hover:-translate-y-1 animate-slide-up" style="animation-delay: 0.5s">
          <div class="w-12 h-12 bg-pink-100 dark:bg-pink-900 rounded-lg flex items-center justify-center mb-4">
            <Camera :size="28" class="text-pink-600 dark:text-pink-300" />
          </div>
          <h3 class="text-xl font-semibold mb-2 text-gray-900 dark:text-white">AI作业批改</h3>
          <p class="text-gray-600 dark:text-gray-300 mb-4">拍照上传,智能批改讲解</p>
          <router-link
            to="/homework-check"
            class="inline-block bg-pink-500 text-white px-4 py-2 rounded hover:bg-pink-600 transition-colors"
          >
            开始批改
          </router-link>
        </div>

        <!-- 教师工作台 (仅教师可见) -->
        <div v-if="authStore.user?.role === 'teacher'" class="bg-gradient-to-br from-indigo-500 to-purple-600 rounded-lg shadow-md p-6 hover:shadow-lg transition-all duration-300 transform hover:-translate-y-1 animate-slide-up text-white" style="animation-delay: 0.6s">
          <div class="w-12 h-12 bg-white bg-opacity-20 rounded-lg flex items-center justify-center mb-4">
            <GraduationCap :size="28" />
          </div>
          <h3 class="text-xl font-semibold mb-2">教师工作台</h3>
          <p class="text-indigo-100 mb-4">AI智能出题，轻松创建试卷</p>
          <router-link
            to="/teacher"
            class="inline-block bg-white text-indigo-600 px-4 py-2 rounded hover:bg-indigo-50 transition-colors font-semibold"
          >
            进入工作台
          </router-link>
        </div>
      </div>
    </div>

    <!-- 帮助按钮 -->
    <button
      @click="startTour"
      class="fixed bottom-6 right-6 w-14 h-14 bg-blue-500 hover:bg-blue-600 text-white rounded-full shadow-lg flex items-center justify-center transition-all duration-200 hover:scale-110 z-40"
      title="新手引导"
    >
      <HelpCircle :size="24" />
    </button>
  </div>
</template>

<script setup lang="ts">
import { onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'
import ThemeToggle from '../components/ThemeToggle.vue'
import { FileText, PenTool, BookOpen, TrendingUp, FileSpreadsheet, Camera, GraduationCap, HelpCircle } from 'lucide-vue-next'
import { useGuide, homeGuideSteps } from '../composables/useGuide'

const router = useRouter()
const authStore = useAuthStore()
const { startGuide } = useGuide()

const handleLogout = () => {
  authStore.logoutAction()
  router.push('/login')
}

// 启动新手引导
const startTour = () => {
  startGuide(homeGuideSteps)
}

// 首次访问时自动显示引导
onMounted(() => {
  const hasSeenGuide = localStorage.getItem('home_guide_seen')
  if (!hasSeenGuide && authStore.isAuthenticated) {
    setTimeout(() => {
      startTour()
      localStorage.setItem('home_guide_seen', 'true')
    }, 1000)
  }
})
</script>