<template>
  <div id="app">
    <router-view v-slot="{ Component }">
      <transition name="fade" mode="out-in">
        <component :is="Component" />
      </transition>
    </router-view>
    <Toast
      :show="toastState.show"
      :message="toastState.message"
      :type="toastState.type"
      @update:show="toastState.show = $event"
    />

    <!-- AI对话助教 -->
    <template v-if="isLoggedIn">
      <AIChatButton :is-open="isChatOpen" @toggle="toggleChat" />
      <AIChatPanel :is-open="isChatOpen" @close="closeChat" />
    </template>

    <!-- 帮助中心 -->
    <HelpCenter :is-open="isHelpOpen" @close="closeHelp" />

    <!-- 全局帮助按钮 -->
    <button
      v-if="isLoggedIn && !isChatOpen"
      @click="openHelp"
      class="fixed bottom-6 left-6 w-14 h-14 bg-gradient-to-r from-blue-500 to-purple-500 hover:from-blue-600 hover:to-purple-600 text-white rounded-full shadow-lg flex items-center justify-center transition-all duration-200 hover:scale-110 z-40"
      title="帮助中心"
    >
      <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <circle cx="12" cy="12" r="10"></circle>
        <path d="M9.09 9a3 3 0 0 1 5.83 1c0 2-3 3-3 3"></path>
        <line x1="12" y1="17" x2="12.01" y2="17"></line>
      </svg>
    </button>
  </div>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue'
import { useAuthStore } from './stores/auth'
import Toast from './components/Toast.vue'
import AIChatButton from './components/AIChatButton.vue'
import AIChatPanel from './components/AIChatPanel.vue'
import HelpCenter from './components/HelpCenter.vue'
import { useToast } from './composables/useToast'

const { toastState } = useToast()
const authStore = useAuthStore()

// 判断是否登录
const isLoggedIn = computed(() => authStore.isAuthenticated)

// AI聊天状态
const isChatOpen = ref(false)
const isHelpOpen = ref(false)

const toggleChat = () => {
  isChatOpen.value = !isChatOpen.value
}

const closeChat = () => {
  isChatOpen.value = false
}

const openHelp = () => {
  isHelpOpen.value = true
}

const closeHelp = () => {
  isHelpOpen.value = false
}
</script>

<style>
#app {
  min-height: 100vh;
}

/* 页面过渡动画 - 增强版 */
.fade-enter-active {
  transition: opacity 0.4s cubic-bezier(0.4, 0, 0.2, 1),
              transform 0.4s cubic-bezier(0.4, 0, 0.2, 1);
}

.fade-leave-active {
  transition: opacity 0.3s cubic-bezier(0.4, 0, 1, 1),
              transform 0.3s cubic-bezier(0.4, 0, 1, 1);
}

.fade-enter-from {
  opacity: 0;
  transform: translateY(16px) scale(0.98);
}

.fade-leave-to {
  opacity: 0;
  transform: translateY(-8px) scale(1.01);
}

.fade-enter-active .fade-leave-active {
  position: absolute;
  width: 100%;
}
</style>