<template>
  <div
    v-if="isOpen"
    class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50 p-4 animate-fade-in"
    @click.self="close"
  >
    <div class="bg-white dark:bg-gray-800 rounded-2xl shadow-2xl max-w-4xl w-full max-h-[90vh] overflow-hidden transform transition-all animate-fade-in-up">
      <!-- 标题栏 -->
      <div class="flex items-center justify-between p-6 border-b border-gray-200 dark:border-gray-700 bg-gradient-to-r from-blue-500 to-purple-500">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 bg-white bg-opacity-20 rounded-lg flex items-center justify-center">
            <HelpCircle :size="24" class="text-white" />
          </div>
          <h2 class="text-2xl font-bold text-white">帮助中心</h2>
        </div>
        <button
          @click="close"
          class="text-white hover:bg-white hover:bg-opacity-20 rounded-lg p-2 transition-colors"
        >
          <X :size="24" />
        </button>
      </div>

      <!-- 标签页 -->
      <div class="flex border-b border-gray-200 dark:border-gray-700 bg-gray-50 dark:bg-gray-900">
        <button
          v-for="tab in tabs"
          :key="tab.id"
          @click="activeTab = tab.id"
          class="flex-1 px-6 py-4 text-sm font-medium transition-all"
          :class="activeTab === tab.id
            ? 'text-blue-600 dark:text-blue-400 border-b-2 border-blue-600 dark:border-blue-400 bg-white dark:bg-gray-800'
            : 'text-gray-600 dark:text-gray-400 hover:text-gray-900 dark:hover:text-gray-200 hover:bg-gray-100 dark:hover:bg-gray-800'"
        >
          <component :is="tab.icon" :size="18" class="inline mr-2" />
          {{ tab.label }}
        </button>
      </div>

      <!-- 内容区域 -->
      <div class="overflow-y-auto p-6 space-y-6" style="max-height: calc(90vh - 180px)">
        <!-- FAQ标签页 -->
        <div v-if="activeTab === 'faq'" class="space-y-4">
          <div
            v-for="(item, index) in faqItems"
            :key="index"
            class="border border-gray-200 dark:border-gray-700 rounded-lg overflow-hidden hover:border-blue-300 dark:hover:border-blue-600 transition-colors"
          >
            <button
              @click="toggleFaq(index)"
              class="w-full flex items-center justify-between p-4 text-left bg-gray-50 dark:bg-gray-900 hover:bg-gray-100 dark:hover:bg-gray-800 transition-colors"
            >
              <div class="flex items-center gap-3 flex-1">
                <div class="flex-shrink-0 w-8 h-8 bg-blue-100 dark:bg-blue-900 rounded-full flex items-center justify-center">
                  <span class="text-blue-600 dark:text-blue-400 font-semibold">{{ index + 1 }}</span>
                </div>
                <span class="font-medium text-gray-900 dark:text-gray-100">{{ item.question }}</span>
              </div>
              <ChevronDown
                :size="20"
                class="text-gray-400 transition-transform flex-shrink-0"
                :class="{ 'transform rotate-180': expandedFaq === index }"
              />
            </button>
            <div
              v-if="expandedFaq === index"
              class="p-4 bg-white dark:bg-gray-800 text-gray-700 dark:text-gray-300 leading-relaxed animate-fade-in-up"
            >
              {{ item.answer }}
            </div>
          </div>
        </div>

        <!-- 快速上手标签页 -->
        <div v-if="activeTab === 'guide'" class="space-y-6">
          <div
            v-for="(step, index) in quickStartSteps"
            :key="index"
            class="flex gap-4"
          >
            <div class="flex-shrink-0">
              <div class="w-10 h-10 bg-gradient-to-br from-blue-500 to-purple-500 rounded-full flex items-center justify-center text-white font-bold">
                {{ index + 1 }}
              </div>
            </div>
            <div class="flex-1">
              <h3 class="text-lg font-semibold text-gray-900 dark:text-gray-100 mb-2">{{ step.title }}</h3>
              <p class="text-gray-700 dark:text-gray-300 leading-relaxed mb-3">{{ step.description }}</p>
              <button
                v-if="step.action"
                @click="handleAction(step.action)"
                class="inline-flex items-center gap-2 text-blue-600 dark:text-blue-400 hover:text-blue-700 dark:hover:text-blue-300 font-medium transition-colors"
              >
                <component :is="step.icon" :size="16" />
                <span>{{ step.actionText }}</span>
                <ArrowRight :size="16" />
              </button>
            </div>
          </div>
        </div>

        <!-- 视频教程标签页 -->
        <div v-if="activeTab === 'video'" class="space-y-4">
          <div class="text-center py-12">
            <Video :size="64" class="text-gray-400 dark:text-gray-600 mx-auto mb-4" />
            <p class="text-gray-600 dark:text-gray-400">视频教程即将上线，敬请期待！</p>
          </div>
        </div>

        <!-- 联系我们标签页 -->
        <div v-if="activeTab === 'contact'" class="space-y-6">
          <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div class="border border-gray-200 dark:border-gray-700 rounded-lg p-6 hover:border-blue-300 dark:hover:border-blue-600 transition-colors">
              <div class="w-12 h-12 bg-blue-100 dark:bg-blue-900 rounded-lg flex items-center justify-center mb-4">
                <Mail :size="24" class="text-blue-600 dark:text-blue-400" />
              </div>
              <h3 class="text-lg font-semibold text-gray-900 dark:text-gray-100 mb-2">邮件支持</h3>
              <p class="text-gray-600 dark:text-gray-400 text-sm mb-3">遇到问题？发送邮件给我们</p>
              <a href="mailto:support@math-practice.com" class="text-blue-600 dark:text-blue-400 hover:underline">
                support@math-practice.com
              </a>
            </div>

            <div class="border border-gray-200 dark:border-gray-700 rounded-lg p-6 hover:border-blue-300 dark:hover:border-blue-600 transition-colors">
              <div class="w-12 h-12 bg-green-100 dark:bg-green-900 rounded-lg flex items-center justify-center mb-4">
                <MessageSquare :size="24" class="text-green-600 dark:text-green-400" />
              </div>
              <h3 class="text-lg font-semibold text-gray-900 dark:text-gray-100 mb-2">在线客服</h3>
              <p class="text-gray-600 dark:text-gray-400 text-sm mb-3">工作日 9:00-18:00</p>
              <button class="text-green-600 dark:text-green-400 hover:underline">
                开始对话
              </button>
            </div>
          </div>

          <div class="border border-gray-200 dark:border-gray-700 rounded-lg p-6">
            <h3 class="text-lg font-semibold text-gray-900 dark:text-gray-100 mb-4">反馈建议</h3>
            <p class="text-gray-600 dark:text-gray-400 text-sm mb-4">
              您的意见对我们很重要，请告诉我们如何改进！
            </p>
            <textarea
              rows="4"
              placeholder="请输入您的建议..."
              class="w-full px-4 py-3 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent dark:bg-gray-700 dark:text-white resize-none"
            ></textarea>
            <div class="flex justify-end mt-4">
              <button class="px-6 py-2 bg-blue-500 text-white rounded-lg hover:bg-blue-600 transition-colors">
                提交反馈
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import {
  HelpCircle,
  X,
  ChevronDown,
  BookOpen,
  Rocket,
  Video,
  MessageCircle,
  Mail,
  MessageSquare,
  ArrowRight,
  FileText,
  PenTool,
  TrendingUp
} from 'lucide-vue-next'
import { useRouter } from 'vue-router'

interface Props {
  isOpen: boolean
}

defineProps<Props>()

const emit = defineEmits<{
  close: []
}>()

const router = useRouter()

const activeTab = ref('faq')
const expandedFaq = ref<number | null>(null)

const tabs = [
  { id: 'faq', label: '常见问题', icon: HelpCircle },
  { id: 'guide', label: '快速上手', icon: Rocket },
  { id: 'video', label: '视频教程', icon: Video },
  { id: 'contact', label: '联系我们', icon: MessageCircle }
]

const faqItems = [
  {
    question: '如何开始练习？',
    answer: '点击首页的"题目生成"卡片，选择难度和题型，然后点击"开始生成"。系统会自动生成练习题，你可以立即开始答题。'
  },
  {
    question: '错题本在哪里查看？',
    answer: '点击首页的"错题本"卡片即可查看所有做错的题目。错题会按照时间倒序排列，方便你随时复习巩固。'
  },
  {
    question: '如何查看学习进度？',
    answer: '点击首页的"学习进度"卡片，可以查看详细的学习统计数据，包括练习次数、准确率、答题时间等，还能生成AI学习报告。'
  },
  {
    question: '教师如何使用AI出题功能？',
    answer: '教师账号登录后，在首页会看到"教师工作台"入口。进入后点击"AI生成试卷"，填写年级、知识点、难度分布等信息，AI会自动生成完整的试卷。'
  },
  {
    question: '生成的试卷可以导出吗？',
    answer: '可以的！在试卷详情页面，点击"导出PDF"按钮，即可将试卷导出为PDF格式，方便打印和分享。'
  },
  {
    question: '如何使用AI批改作业功能？',
    answer: '点击首页的"AI作业批改"卡片，上传作业照片，AI会自动识别题目和答案，给出批改结果和详细讲解。'
  },
  {
    question: '暗色模式如何开启？',
    answer: '点击页面右上角的主题切换按钮（太阳/月亮图标），即可在亮色模式和暗色模式之间切换。'
  },
  {
    question: '我的数据会被保存吗？',
    answer: '是的，所有练习记录、错题、学习进度都会自动保存到您的账号中，换设备登录也能查看。'
  }
]

const quickStartSteps = [
  {
    title: '注册账号',
    description: '首先注册一个账号，选择学生或教师身份。学生可以进行练习和查看进度，教师可以使用AI出题功能。',
    icon: FileText,
    action: '/register',
    actionText: '立即注册'
  },
  {
    title: '生成题目',
    description: '选择适合的难度和题型，系统会自动生成练习题。支持加法、减法、乘法、除法等多种运算类型。',
    icon: FileText,
    action: '/generator',
    actionText: '开始生成'
  },
  {
    title: '在线练习',
    description: '在答题区输入答案，点击提交。系统会立即告诉你答案是否正确，错题会自动加入错题本。',
    icon: PenTool,
    action: '/practice',
    actionText: '开始练习'
  },
  {
    title: '查看进度',
    description: '定期查看学习进度，了解自己的学习情况。可以生成AI学习报告，获得个性化的学习建议。',
    icon: TrendingUp,
    action: '/progress',
    actionText: '查看进度'
  }
]

const toggleFaq = (index: number) => {
  expandedFaq.value = expandedFaq.value === index ? null : index
}

const close = () => {
  emit('close')
}

const handleAction = (path: string) => {
  close()
  router.push(path)
}
</script>
