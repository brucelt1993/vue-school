/**
 * AI对话助教API
 */

export interface ChatMessage {
  id: number
  conversation_id: number
  role: 'user' | 'assistant' | 'system'
  content: string
  created_at: string
}

export interface Conversation {
  id: number
  user_id: number
  title: string | null
  context: string | null
  created_at: string
  updated_at: string
}

export interface ConversationDetail extends Conversation {
  messages: ChatMessage[]
}

/**
 * 流式对话
 * @param message 用户消息
 * @param conversationId 会话ID（可选）
 * @param context 对话上下文（可选）
 * @param onChunk 接收到文本块时的回调
 * @param onDone 对话完成时的回调（返回会话ID）
 * @param onError 发生错误时的回调
 */
export async function chatStream(
  message: string,
  conversationId: number | null = null,
  context: string | null = null,
  onChunk: (text: string) => void,
  onDone: (conversationId: number) => void,
  onError: (error: string) => void
) {
  try {
    const token = localStorage.getItem('access_token')
    if (!token) {
      throw new Error('未登录')
    }

    const baseUrl = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api/v1'

    const response = await fetch(`${baseUrl}/chat/stream`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${token}`
      },
      body: JSON.stringify({
        message,
        conversation_id: conversationId,
        context
      })
    })

    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`)
    }

    const reader = response.body?.getReader()
    if (!reader) {
      throw new Error('无法读取响应流')
    }

    const decoder = new TextDecoder()
    let buffer = ''

    while (true) {
      const { done, value } = await reader.read()

      if (done) break

      buffer += decoder.decode(value, { stream: true })

      // 处理SSE数据
      const lines = buffer.split('\n\n')
      buffer = lines.pop() || '' // 保留不完整的行

      for (const line of lines) {
        if (line.startsWith('data: ')) {
          const data = line.substring(6)

          // 检查是否是结束标记
          if (data.startsWith('[DONE:')) {
            const convId = parseInt(data.substring(6, data.length - 1))
            onDone(convId)
            return
          }

          // 检查是否是错误
          if (data.startsWith('[ERROR:')) {
            const errorMsg = data.substring(7, data.length - 1)
            onError(errorMsg)
            return
          }

          // 正常的文本块
          onChunk(data)
        }
      }
    }
  } catch (error: any) {
    onError(error.message || '对话失败')
  }
}

/**
 * 获取对话列表
 */
export async function getConversations(skip = 0, limit = 20): Promise<Conversation[]> {
  const token = localStorage.getItem('access_token')
  const baseUrl = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api/v1'

  const response = await fetch(`${baseUrl}/chat/conversations?skip=${skip}&limit=${limit}`, {
    headers: {
      'Authorization': `Bearer ${token}`
    }
  })

  if (!response.ok) {
    throw new Error('获取对话列表失败')
  }

  return response.json()
}

/**
 * 获取对话详情
 */
export async function getConversationDetail(conversationId: number): Promise<ConversationDetail> {
  const token = localStorage.getItem('access_token')
  const baseUrl = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api/v1'

  const response = await fetch(`${baseUrl}/chat/conversations/${conversationId}`, {
    headers: {
      'Authorization': `Bearer ${token}`
    }
  })

  if (!response.ok) {
    throw new Error('获取对话详情失败')
  }

  return response.json()
}

/**
 * 删除对话
 */
export async function deleteConversation(conversationId: number): Promise<void> {
  const token = localStorage.getItem('access_token')
  const baseUrl = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api/v1'

  const response = await fetch(`${baseUrl}/chat/conversations/${conversationId}`, {
    method: 'DELETE',
    headers: {
      'Authorization': `Bearer ${token}`
    }
  })

  if (!response.ok) {
    throw new Error('删除对话失败')
  }
}
