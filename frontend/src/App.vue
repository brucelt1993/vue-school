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
  </div>
</template>

<script setup lang="ts">
import Toast from './components/Toast.vue'
import { useToast } from './composables/useToast'

const { toastState } = useToast()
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