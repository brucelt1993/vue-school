<template>
  <div class="ai-chat-panel" :class="{ 'open': isOpen }">
    <!-- 头部 -->
    <div class="chat-header">
      <div class="flex items-center gap-2">
        <div class="w-2 h-2 rounded-full bg-green-400 animate-pulse"></div>
        <span class="font-semibold">AI数学助教</span>
      </div>
      <button @click="$emit('close')" class="close-btn">
        <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
        </svg>
      </button>
    </div>

    <!-- 消息列表 -->
    <div ref="messagesContainer" class="messages-container">
      <div v-if="messages.length === 0" class="empty-state">
        <div class="text-6xl mb-4">🤖</div>
        <h3 class="text-lg font-semibold text-gray-700 mb-2">你好！我是AI数学助教</h3>
        <p class="text-sm text-gray-500">有什么数学问题可以问我哦~</p>
        <div class="mt-6 space-y-2">
          <button
            v-for="suggestion in suggestions"
            :key="suggestion"
            @click="sendMessage(suggestion)"
            class="suggestion-btn"
          >
            {{ suggestion }}
          </button>
        </div>
      </div>

      <div v-for="(msg, index) in messages" :key="index" class="message" :class="msg.role">
        <div class="message-avatar">
          <span v-if="msg.role === 'user'">👤</span>
          <span v-else>🤖</span>
        </div>
        <div class="message-content">
          <div class="message-text" v-html="formatMessage(msg.content)"></div>
          <div class="message-time">{{ formatTime(msg.timestamp) }}</div>
        </div>
      </div>

      <!-- 正在输入指示器 -->
      <div v-if="isTyping" class="message assistant">
        <div class="message-avatar">🤖</div>
        <div class="message-content">
          <div class="typing-indicator">
            <span></span>
            <span></span>
            <span></span>
          </div>
        </div>
      </div>
    </div>

    <!-- 输入区域 -->
    <div class="input-container">
      <textarea
        v-model="inputMessage"
        @keydown.enter.exact.prevent="handleSend"
        placeholder="输入你的问题..."
        rows="1"
        :disabled="isSending"
      ></textarea>
      <button
        @click="handleSend"
        :disabled="!inputMessage.trim() || isSending"
        class="send-btn"
      >
        <svg v-if="!isSending" class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 19l9 2-9-18-9 18 9-2zm0 0v-8" />
        </svg>
        <svg v-else class="w-5 h-5 animate-spin" fill="none" viewBox="0 0 24 24">
          <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
          <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
        </svg>
      </button>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, nextTick, watch } from 'vue'
import { chatStream } from '@/api/chat'
import { useToast } from '@/composables/useToast'

const toast = useToast()

defineProps<{
  isOpen: boolean
  context?: string  // 对话上下文（如当前题目）
}>()

const emit = defineEmits<{
  (e: 'close'): void
}>()

interface Message {
  role: 'user' | 'assistant'
  content: string
  timestamp: Date
}

const messages = ref<Message[]>([])
const inputMessage = ref('')
const isSending = ref(false)
const isTyping = ref(false)
const conversationId = ref<number | null>(null)
const messagesContainer = ref<HTMLElement>()

const suggestions = [
  '这道题怎么做？',
  '为什么答案是这个？',
  '有没有简单的方法？',
  '能举个例子吗？'
]

// 发送消息
const sendMessage = async (message?: string) => {
  const text = message || inputMessage.value.trim()
  if (!text || isSending.value) return

  // 添加用户消息
  messages.value.push({
    role: 'user',
    content: text,
    timestamp: new Date()
  })

  inputMessage.value = ''
  isSending.value = true
  isTyping.value = true

  // 滚动到底部
  await scrollToBottom()

  // 准备接收AI回复
  let assistantMessage = ''

  try {
    await chatStream(
      text,
      conversationId.value,
      undefined,
      // onChunk: 接收文本块
      (chunk: string) => {
        assistantMessage += chunk

        // 更新或添加AI消息
        const lastMsg = messages.value[messages.value.length - 1]
        if (lastMsg && lastMsg.role === 'assistant') {
          lastMsg.content = assistantMessage
        } else {
          isTyping.value = false
          messages.value.push({
            role: 'assistant',
            content: assistantMessage,
            timestamp: new Date()
          })
        }

        // 滚动到底部
        scrollToBottom()
      },
      // onDone: 对话完成
      (convId: number) => {
        conversationId.value = convId
        isSending.value = false
        isTyping.value = false
        scrollToBottom()
      },
      // onError: 发生错误
      (error: string) => {
        toast.error(error)
        isSending.value = false
        isTyping.value = false

        // 添加错误消息
        messages.value.push({
          role: 'assistant',
          content: '抱歉，我遇到了一些问题，请稍后再试。',
          timestamp: new Date()
        })
      }
    )
  } catch (error: any) {
    toast.error(error.message || '发送失败')
    isSending.value = false
    isTyping.value = false
  }
}

// 处理发送
const handleSend = () => {
  sendMessage()
}

// 滚动到底部
const scrollToBottom = async () => {
  await nextTick()
  if (messagesContainer.value) {
    messagesContainer.value.scrollTop = messagesContainer.value.scrollHeight
  }
}

// 格式化消息（支持简单的换行）
const formatMessage = (text: string) => {
  return text.replace(/\n/g, '<br>')
}

// 格式化时间
const formatTime = (date: Date) => {
  return date.toLocaleTimeString('zh-CN', { hour: '2-digit', minute: '2-digit' })
}

// 监听打开状态
watch(() => messagesContainer.value, () => {
  scrollToBottom()
})
</script>

<style scoped>
.ai-chat-panel {
  position: fixed;
  bottom: 80px;
  right: 20px;
  width: 380px;
  height: 600px;
  background: white;
  border-radius: 16px;
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.1);
  display: flex;
  flex-direction: column;
  transform: translateY(120%) scale(0.9);
  opacity: 0;
  transition: all 0.3s ease;
  z-index: 1000;
}

.ai-chat-panel.open {
  transform: translateY(0) scale(1);
  opacity: 1;
}

.chat-header {
  padding: 16px 20px;
  border-bottom: 1px solid #e5e7eb;
  display: flex;
  align-items: center;
  justify-content: space-between;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border-radius: 16px 16px 0 0;
}

.close-btn {
  padding: 4px;
  border-radius: 6px;
  transition: background 0.2s;
}

.close-btn:hover {
  background: rgba(255, 255, 255, 0.2);
}

.messages-container {
  flex: 1;
  overflow-y: auto;
  padding: 20px;
  scroll-behavior: smooth;
}

.empty-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  height: 100%;
  text-align: center;
}

.suggestion-btn {
  display: block;
  width: 100%;
  padding: 8px 16px;
  background: #f3f4f6;
  border-radius: 8px;
  text-align: left;
  font-size: 14px;
  color: #6b7280;
  transition: all 0.2s;
}

.suggestion-btn:hover {
  background: #e5e7eb;
  color: #374151;
}

.message {
  display: flex;
  gap: 12px;
  margin-bottom: 16px;
}

.message.user {
  flex-direction: row-reverse;
}

.message-avatar {
  flex-shrink: 0;
  width: 36px;
  height: 36px;
  border-radius: 50%;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 18px;
}

.message.user .message-avatar {
  background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
}

.message-content {
  flex: 1;
  max-width: 70%;
}

.message.user .message-content {
  display: flex;
  flex-direction: column;
  align-items: flex-end;
}

.message-text {
  padding: 12px 16px;
  border-radius: 12px;
  background: #f3f4f6;
  color: #1f2937;
  line-height: 1.5;
  word-break: break-word;
}

.message.user .message-text {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
}

.message-time {
  font-size: 11px;
  color: #9ca3af;
  margin-top: 4px;
}

.typing-indicator {
  display: flex;
  gap: 4px;
  padding: 12px 16px;
  background: #f3f4f6;
  border-radius: 12px;
  width: fit-content;
}

.typing-indicator span {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: #9ca3af;
  animation: typing 1.4s infinite;
}

.typing-indicator span:nth-child(2) {
  animation-delay: 0.2s;
}

.typing-indicator span:nth-child(3) {
  animation-delay: 0.4s;
}

@keyframes typing {
  0%, 60%, 100% {
    opacity: 0.3;
    transform: translateY(0);
  }
  30% {
    opacity: 1;
    transform: translateY(-8px);
  }
}

.input-container {
  padding: 16px;
  border-top: 1px solid #e5e7eb;
  display: flex;
  gap: 12px;
  align-items: flex-end;
}

textarea {
  flex: 1;
  padding: 10px 12px;
  border: 1px solid #e5e7eb;
  border-radius: 8px;
  resize: none;
  max-height: 100px;
  font-family: inherit;
  font-size: 14px;
}

textarea:focus {
  outline: none;
  border-color: #667eea;
}

.send-btn {
  flex-shrink: 0;
  width: 40px;
  height: 40px;
  border-radius: 8px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.2s;
}

.send-btn:hover:not(:disabled) {
  transform: scale(1.05);
  box-shadow: 0 4px 12px rgba(102, 126, 234, 0.4);
}

.send-btn:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}
</style>
