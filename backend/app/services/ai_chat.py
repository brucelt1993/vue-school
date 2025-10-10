"""
AI对话助教服务
"""
import logging
from typing import List, Dict, AsyncGenerator, Optional
from openai import OpenAI
from app.core.config import settings

logger = logging.getLogger(__name__)


class AIChatService:
    """AI对话助教服务"""

    def __init__(self):
        """初始化OpenAI客户端"""
        self.client = OpenAI(
            api_key=settings.OPENAI_API_KEY,
            base_url=settings.OPENAI_BASE_URL,
            timeout=settings.OPENAI_TIMEOUT
        )
        self.model = settings.OPENAI_MODEL

    async def chat_stream(
        self,
        message: str,
        history: List[Dict[str, str]] = None,
        context: Optional[str] = None
    ) -> AsyncGenerator[str, None]:
        """
        流式对话

        Args:
            message: 用户消息
            history: 对话历史
            context: 对话上下文（如当前题目）

        Yields:
            AI回复的文本块
        """
        try:
            # 构建系统提示词
            system_prompt = """你是一个专业的小学数学AI助教。

你的职责：
1. 帮助小学生理解数学概念和解题方法
2. 用简单易懂的语言讲解
3. 鼓励学生独立思考，不直接给出答案
4. 提供循序渐进的提示和引导
5. 保持耐心和友好

回答要求：
- 语言简单，适合小学生理解
- 举例说明，使用生活中的例子
- 鼓励为主，激发学习兴趣
- 如果是计算题，引导解题思路而不是直接计算
- 回答简洁，控制在200字以内"""

            # 如果有上下文（当前题目），添加到系统提示中
            if context:
                system_prompt += f"\n\n当前学生正在做的题目：{context}"

            # 构建消息列表
            messages = [{"role": "system", "content": system_prompt}]

            # 添加历史消息
            if history:
                messages.extend(history)

            # 添加当前消息
            messages.append({"role": "user", "content": message})

            # 调用OpenAI流式API
            logger.info(f"开始流式对话，消息数：{len(messages)}")

            stream = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                stream=True,  # 开启流式响应
                max_tokens=500,
                temperature=0.7
            )

            # 流式返回内容
            for chunk in stream:
                if chunk.choices[0].delta.content:
                    content = chunk.choices[0].delta.content
                    yield content

            logger.info("流式对话完成")

        except Exception as e:
            logger.error(f"AI对话失败: {str(e)}")
            yield f"\n\n抱歉，我遇到了一些问题：{str(e)}"

    async def chat(
        self,
        message: str,
        history: List[Dict[str, str]] = None,
        context: Optional[str] = None
    ) -> str:
        """
        非流式对话（一次性返回完整回复）

        Args:
            message: 用户消息
            history: 对话历史
            context: 对话上下文

        Returns:
            AI的完整回复
        """
        try:
            # 构建系统提示词
            system_prompt = """你是一个专业的小学数学AI助教。

你的职责：
1. 帮助小学生理解数学概念和解题方法
2. 用简单易懂的语言讲解
3. 鼓励学生独立思考，不直接给出答案
4. 提供循序渐进的提示和引导
5. 保持耐心和友好

回答要求：
- 语言简单，适合小学生理解
- 举例说明，使用生活中的例子
- 鼓励为主，激发学习兴趣
- 如果是计算题，引导解题思路而不是直接计算
- 回答简洁，控制在200字以内"""

            if context:
                system_prompt += f"\n\n当前学生正在做的题目：{context}"

            # 构建消息列表
            messages = [{"role": "system", "content": system_prompt}]
            if history:
                messages.extend(history)
            messages.append({"role": "user", "content": message})

            # 调用OpenAI API
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                max_tokens=500,
                temperature=0.7
            )

            return response.choices[0].message.content.strip()

        except Exception as e:
            logger.error(f"AI对话失败: {str(e)}")
            return f"抱歉，我遇到了一些问题：{str(e)}"


# 创建全局实例
ai_chat_service = AIChatService()
