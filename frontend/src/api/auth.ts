/**
 * 认证相关 API
 */
import request from './request'

export interface RegisterData {
  username: string
  email: string
  password: string
  nickname?: string
}

export interface LoginData {
  username: string
  password: string
}

export interface User {
  id: number
  username: string
  email: string
  nickname: string | null
  avatar_url: string | null
  role: string
  is_active: boolean
  created_at: string
  updated_at: string
}

// 后端统一响应格式
export interface ApiResponse<T = any> {
  code: number
  message: string
  data: T
}

export interface AuthResponse {
  access_token: string
  token_type: string
  user: User
}

/**
 * 用户注册
 */
export const register = (data: RegisterData) => {
  return request.post<ApiResponse<{ user: User }>>('/auth/register', data)
}

/**
 * 用户登录
 */
export const login = (data: LoginData) => {
  return request.post<ApiResponse<AuthResponse>>('/auth/login', data)
}

/**
 * 获取当前用户信息
 */
export const getCurrentUser = () => {
  return request.get<ApiResponse<{ user: User }>>('/auth/me')
}

/**
 * 用户登出
 */
export const logout = () => {
  return request.post('/auth/logout')
}
