/**
 * 学习报告相关API
 */
import request from './request'
import axios from 'axios'

// 创建一个专门用于AI报告生成的请求实例，超时时间设置为60秒
const aiReportRequest = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api/v1',
  timeout: 60000, // 60秒超时
  headers: {
    'Content-Type': 'application/json'
  }
})

// 添加请求拦截器，自动添加token
aiReportRequest.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('access_token')
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  (error) => {
    return Promise.reject(error)
  }
)

// 添加响应拦截器
aiReportRequest.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('access_token')
      window.location.href = '/login'
    }
    return Promise.reject(error)
  }
)

/**
 * 生成学习报告
 * @param period 报告周期 (week/month)
 */
export const generateLearningReport = (period: 'week' | 'month') => {
  return aiReportRequest.post('/ai/generate-report', null, {
    params: { period }
  })
}

/**
 * 获取学习报告列表
 * @param limit 返回数量限制
 */
export const getLearningReports = (limit: number = 10) => {
  return request.get('/ai/reports', {
    params: { limit }
  })
}

/**
 * 获取单个学习报告详情
 * @param reportId 报告ID
 */
export const getLearningReport = (reportId: number) => {
  return request.get(`/ai/reports/${reportId}`)
}
