/**
 * 作业批改相关API
 */
import request from './request'

export interface HomeworkQuestion {
  id: number
  homework_id: number
  question_index: number
  question_content: string
  student_answer: string | null
  correct_answer: string
  is_correct: number // 0=未判断, 1=正确, 2=错误
  explanation: string | null
  created_at: string
}

export interface Homework {
  id: number
  user_id: number
  title: string | null
  image_url: string
  status: 'pending' | 'processing' | 'completed' | 'failed'
  total_questions: number
  correct_count: number
  wrong_count: number
  score: number | null
  ai_feedback: string | null
  created_at: string
  completed_at: string | null
}

export interface HomeworkDetail extends Homework {
  questions: HomeworkQuestion[]
}

export interface HomeworkCheckResult {
  homework_id: number
  status: string
  total_questions: number
  correct_count: number
  wrong_count: number
  score: number
  ai_feedback: string
  questions: HomeworkQuestion[]
}

/**
 * 上传作业图片
 */
export function uploadHomework(file: File, title?: string) {
  const formData = new FormData()
  formData.append('file', file)
  if (title) {
    formData.append('title', title)
  }

  return request.post<Homework>('/homework/upload', formData, {
    headers: {
      'Content-Type': 'multipart/form-data'
    }
  })
}

/**
 * 批改作业
 * 注意：AI批改需要调用OpenAI API，可能需要较长时间，因此设置60秒超时
 */
export function checkHomework(homeworkId: number) {
  return request.post<HomeworkCheckResult>(`/homework/${homeworkId}/check`, {}, {
    timeout: 60000 // 60秒超时，因为AI识别图片需要较长时间
  })
}

/**
 * 获取作业列表
 */
export function getHomeworkList(skip = 0, limit = 20) {
  return request.get<Homework[]>('/homework/list', {
    params: { skip, limit }
  })
}

/**
 * 获取作业详情
 */
export function getHomeworkDetail(homeworkId: number) {
  return request.get<HomeworkDetail>(`/homework/${homeworkId}`)
}

/**
 * 删除作业
 */
export function deleteHomework(homeworkId: number) {
  return request.delete(`/homework/${homeworkId}`)
}
