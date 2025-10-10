/**
 * 教师端API - AI出题助手
 */
import request from './request'

export interface DifficultyDistribution {
  easy: number
  medium: number
  hard: number
}

export interface GeneratePaperRequest {
  title: string
  description?: string
  knowledge_points: string
  grade: string
  total_questions: number
  total_score: number
  difficulty: 'easy' | 'medium' | 'hard'
  difficulty_distribution?: DifficultyDistribution
}

export interface PaperQuestion {
  id: number
  paper_id: number
  question_number: number
  question_type: string
  question_content: string
  answer: string
  explanation: string | null
  difficulty: string
  score: number
  created_at: string
}

export interface TeacherPaper {
  id: number
  teacher_id: number
  title: string
  description: string | null
  knowledge_points: string
  grade: string | null
  difficulty: string
  total_questions: number
  total_score: number
  status: 'draft' | 'published' | 'archived'
  questions_data: any
  difficulty_distribution: any
  created_at: string
  updated_at: string
}

export interface TeacherPaperDetail extends TeacherPaper {
  questions: PaperQuestion[]
}

/**
 * AI生成试卷
 */
export function generatePaper(data: GeneratePaperRequest) {
  return request.post<TeacherPaper>('/teacher/papers/generate', data, {
    timeout: 60000  // 60秒超时，因为AI生成需要较长时间
  })
}

/**
 * 获取试卷列表
 */
export function getPaperList(skip = 0, limit = 20, status?: string) {
  return request.get<TeacherPaper[]>('/teacher/papers', {
    params: { skip, limit, status }
  })
}

/**
 * 获取试卷详情
 */
export function getPaperDetail(paperId: number) {
  return request.get<TeacherPaperDetail>(`/teacher/papers/${paperId}`)
}

/**
 * 更新试卷状态
 */
export function updatePaperStatus(paperId: number, status: string) {
  return request.patch<TeacherPaper>(`/teacher/papers/${paperId}/status`, { status })
}

/**
 * 删除试卷
 */
export function deletePaper(paperId: number) {
  return request.delete(`/teacher/papers/${paperId}`)
}

/**
 * 导出试卷PDF
 */
export function exportPaperPdf(paperId: number) {
  return request.get(`/teacher/papers/${paperId}/export`, {
    responseType: 'blob'  // 重要：告诉axios返回二进制数据
  })
}
