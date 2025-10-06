/**
 * Toast 消息提示 Composable
 */
import { ref } from 'vue'

interface ToastState {
  show: boolean
  message: string
  type: 'success' | 'error' | 'warning' | 'info'
}

const toastState = ref<ToastState>({
  show: false,
  message: '',
  type: 'info'
})

export function useToast() {
  const showToast = (message: string, type: 'success' | 'error' | 'warning' | 'info' = 'info') => {
    toastState.value = {
      show: true,
      message,
      type
    }
  }

  const success = (message: string) => showToast(message, 'success')
  const error = (message: string) => showToast(message, 'error')
  const warning = (message: string) => showToast(message, 'warning')
  const info = (message: string) => showToast(message, 'info')

  return {
    toastState,
    showToast,
    success,
    error,
    warning,
    info
  }
}