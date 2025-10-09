/**
 * 错题本相关API
 */
import request from './request'

export interface WrongQuestion {
  id: number
  question_content: string
  correct_answer: string
  wrong_answer: string
  wrong_count: number
  is_mastered: number
  created_at: string
  updated_at: string
}

export interface WrongQuestionStats {
  total: number
  not_mastered: number
  mastered: number
  mastery_rate: number
  most_wrong: Array<{
    question: string
    count: number
  }>
}

/**
 * 获取错题列表
 */
export const getWrongQuestionList = (page: number = 1, page_size: number = 10, is_mastered?: number) => {
  return request.get('/wrong-questions/', {
    params: {
      page,
      page_size,
      ...(is_mastered !== undefined && { is_mastered })
    }
  })
}

/**
 * 获取错题统计
 */
export const getWrongQuestionStats = () => {
  return request.get('/wrong-questions/stats')
}

/**
 * 更新错题状态
 */
export const updateWrongQuestion = (id: number, is_mastered: number) => {
  return request.patch(`/wrong-questions/${id}`, { is_mastered })
}

/**
 * 删除错题
 */
export const deleteWrongQuestion = (id: number) => {
  return request.delete(`/wrong-questions/${id}`)
}

/**
 * 练习推荐配置
 */
export interface PracticeConfig {
  question_type: string
  difficulty: string
  count: number
}

/**
 * 推荐项
 */
export interface Recommendation {
  weakness_type: string
  description: string
  practice_config: PracticeConfig
  reason: string
}

/**
 * 推荐结果
 */
export interface RecommendationResult {
  success: boolean
  recommendations: Recommendation[]
  summary: string
  error?: string
}

/**
 * 获取AI智能推荐
 */
export const getPracticeRecommendations = (grade: string = 'grade1', limit: number = 10) => {
  return request.post('/wrong-questions/recommend', null, {
    params: {
      grade,
      limit
    }
  })
}