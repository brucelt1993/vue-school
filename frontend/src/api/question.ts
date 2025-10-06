import request from './request'

export interface QuestionConfig {
  grade: string
  operation_type: string
  number_range: string
  total_questions: number
  layout?: string
  question_format?: string
  special_practice?: string  // 专项练习类型: none, fill_blank, make_ten, carry_addition, borrow_subtraction, compare
}

export interface Question {
  index: number
  content: string
  answer: string
  difficulty?: string
}

/**
 * 生成题目
 */
export const generateQuestions = (config: QuestionConfig) => {
  return request.post('/questions/generate', config)
}

/**
 * 验证答案
 */
export const validateAnswer = (question: string, answer: string) => {
  return request.post('/questions/validate', { question, answer })
}

/**
 * 导出PDF
 */
export const exportPDF = (config: QuestionConfig) => {
  return request.post('/questions/export-pdf', config)
}

/**
 * 获取PDF状态
 */
export const getPDFStatus = (taskId: string) => {
  return request.get(`/questions/pdf-status/${taskId}`)
}

/**
 * 获取指定年级的专项练习列表
 */
export const getGradePractices = (grade: string) => {
  return request.get(`/questions/practices/${grade}`)
}