/**
 * 试卷相关API
 */
import request from './request'

export interface ExamSection {
  title: string
  total_questions: number
  score_per_question: number
  special_practice?: string
  operation_type: string
  number_range: string
  question_format?: string
}

export interface ExamConfig {
  grade: string
  title: string
  total_score: number
  duration: number
  layout_type?: string  // 排版类型: single, double, compact
  sections: ExamSection[]
}

export interface ExamCreateRequest {
  config: ExamConfig
}

/**
 * 预览试卷
 */
export const previewExam = (data: ExamCreateRequest) => {
  return request.post('/exams/preview', data)
}

/**
 * 生成试卷
 */
export const generateExam = (data: ExamCreateRequest) => {
  return request.post('/exams/generate', data)
}

/**
 * 获取试卷列表
 */
export const getExamList = (params?: {
  skip?: number
  limit?: number
  grade?: string
}) => {
  return request.get('/exams/list', { params })
}

/**
 * 获取指定年级的试卷模板
 */
export const getExamTemplates = (grade: string) => {
  return request.get(`/exams/templates/${grade}`)
}

/**
 * 获取试卷详情
 */
export const getExamDetail = (examId: number) => {
  return request.get(`/exams/${examId}`)
}

/**
 * 下载试卷PDF
 */
export const downloadExamPdf = (examId: number) => {
  const baseURL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api/v1'
  return `${baseURL}/exams/${examId}/download`
}

/**
 * 删除试卷
 */
export const deleteExam = (examId: number) => {
  return request.delete(`/exams/${examId}`)
}
