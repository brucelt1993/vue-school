import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { login, register, getCurrentUser, type User, type LoginData, type RegisterData } from '../api/auth'

export const useAuthStore = defineStore('auth', () => {
  // State
  const user = ref<User | null>(null)
  const token = ref<string | null>(localStorage.getItem('access_token'))

  // Getters
  const isAuthenticated = computed(() => !!token.value && !!user.value)
  const isGuest = computed(() => !isAuthenticated.value)

  // Actions
  const setToken = (newToken: string) => {
    token.value = newToken
    localStorage.setItem('access_token', newToken)
  }

  const clearToken = () => {
    token.value = null
    localStorage.removeItem('access_token')
  }

  const setUser = (newUser: User) => {
    user.value = newUser
  }

  const clearUser = () => {
    user.value = null
  }

  // 登录
  const loginAction = async (loginData: LoginData) => {
    try {
      const res = await login(loginData)
      if (res.data.code === 200) {
        const { access_token, user: userData } = res.data.data
        setToken(access_token)
        setUser(userData)
        return { success: true, message: '登录成功' }
      } else {
        return { success: false, message: res.data.message || '登录失败' }
      }
    } catch (error: any) {
      return { success: false, message: error.response?.data?.message || '登录失败' }
    }
  }

  // 注册
  const registerAction = async (registerData: RegisterData) => {
    try {
      const res = await register(registerData)
      if (res.data.code === 200) {
        return { success: true, message: '注册成功，请登录' }
      } else {
        return { success: false, message: res.data.message || '注册失败' }
      }
    } catch (error: any) {
      return { success: false, message: error.response?.data?.message || '注册失败' }
    }
  }

  // 获取当前用户信息
  const fetchCurrentUser = async () => {
    if (!token.value) return

    try {
      const res = await getCurrentUser()
      if (res.data.code === 200) {
        setUser(res.data.data.user)
      } else {
        // Token 无效，清除
        clearToken()
        clearUser()
      }
    } catch (error) {
      // Token 无效，清除
      clearToken()
      clearUser()
    }
  }

  // 登出
  const logoutAction = () => {
    clearToken()
    clearUser()
  }

  // 初始化时获取用户信息
  if (token.value) {
    fetchCurrentUser()
  }

  return {
    // State
    user,
    token,
    // Getters
    isAuthenticated,
    isGuest,
    // Actions
    loginAction,
    registerAction,
    logoutAction,
    fetchCurrentUser
  }
})
