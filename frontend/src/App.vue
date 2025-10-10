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
  </div>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue'
import { useAuthStore } from './stores/auth'
import Toast from './components/Toast.vue'
import AIChatButton from './components/AIChatButton.vue'
import AIChatPanel from './components/AIChatPanel.vue'
import { useToast } from './composables/useToast'

const { toastState } = useToast()
const authStore = useAuthStore()

// 判断是否登录
const isLoggedIn = computed(() => authStore.isAuthenticated)

// AI聊天状态
const isChatOpen = ref(false)

const toggleChat = () => {
  isChatOpen.value = !isChatOpen.value
}

const closeChat = () => {
  isChatOpen.value = false
}
</script>

<style>
#app {
  min-height: 100vh;
}

/* 页面过渡动画 */
.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.3s ease, transform 0.3s ease;
}

.fade-enter-from {
  opacity: 0;
  transform: translateY(10px);
}

.fade-leave-to {
  opacity: 0;
  transform: translateY(-10px);
}
</style>