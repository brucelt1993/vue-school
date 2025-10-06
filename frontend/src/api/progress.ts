/**
 * 学习进度相关API
 */
import request from './request'

/**
 * 获取进度概览
 */
export const getProgressOverview = () => {
  return request.get('/progress/overview')
}

/**
 * 获取学习趋势
 */
export const getProgressTrend = (days: number = 7) => {
  return request.get('/progress/trend', { params: { days } })
}

/**
 * 获取最近练习
 */
export const getRecentPractices = (limit: number = 10) => {
  return request.get('/progress/recent', { params: { limit } })
}