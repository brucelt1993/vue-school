/**
 * 练习记录相关API
 */
import request from './request'

export interface AnswerRecord {
  question_index: number
  question_content: string
  correct_answer: string
  user_answer: string | null
  is_correct: number
  time_spent: number | null
}

export interface PracticeData {
  mode: string
  config: any
  questions: any[]
  answers: AnswerRecord[]
  total_questions: number
  correct_count: number
  wrong_count: number
  score: number
  time_spent: number
}

export interface PracticeRecord {
  id: number
  mode: string
  total_questions: number
  correct_count: number
  wrong_count: number
  score: number
  time_spent: number
  created_at: string
  finished_at: string
}

/**
 * 保存练习记录
 */
export const savePracticeRecord = (data: PracticeData) => {
  return request.post('/practices/', data)
}

/**
 * 获取练习记录列表
 */
export const getPracticeList = (page: number = 1, page_size: number = 10) => {
  return request.get('/practices/', { params: { page, page_size } })
}

/**
 * 获取练习记录详情
 */
export const getPracticeDetail = (practiceId: number) => {
  return request.get(`/practices/${practiceId}`)
}