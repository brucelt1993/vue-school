/**
 * AI助教相关API
 */
import request from './request'

export interface ExplainErrorRequest {
  question: string
  user_answer: string
  correct_answer: string
  grade?: string
}

export interface ExplainErrorResponse {
  success: boolean
  explanation: string
  error: string
}

/**
 * AI错题解析
 */
export const explainError = (data: ExplainErrorRequest) => {
  return request.post<ExplainErrorResponse>('/ai/explain-error', data)
}

/**
 * 检查AI服务健康状态
 */
export const checkAIHealth = () => {
  return request.get('/ai/health')
}
