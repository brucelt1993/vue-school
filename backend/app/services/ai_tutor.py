"""
AI错题解析服务
"""
import logging
from openai import OpenAI, APIError, APITimeoutError
from app.core.config import settings

logger = logging.getLogger(__name__)


class AITutor:
    """AI家教 - 错题解析"""

    def __init__(self):
        """初始化OpenAI客户端"""
        self.client = None
        self._initialize_client()

    def _initialize_client(self):
        """初始化OpenAI客户端"""
        try:
            if not settings.OPENAI_API_KEY:
                logger.warning("OPENAI_API_KEY未配置，AI错题解析功能将不可用")
                return

            self.client = OpenAI(
                api_key=settings.OPENAI_API_KEY,
                base_url=settings.OPENAI_BASE_URL,
                timeout=settings.OPENAI_TIMEOUT
            )
            logger.info(f"OpenAI客户端初始化成功 - Base URL: {settings.OPENAI_BASE_URL}")
        except Exception as e:
            logger.error(f"OpenAI客户端初始化失败: {e}")
            self.client = None

    def explain_error(
        self,
        question: str,
        user_answer: str,
        correct_answer: str,
        grade: str = "grade1",
        stream: bool = False
    ):
        """
        解析错题

        Args:
            question: 题目内容 (如: "25 + 38")
            user_answer: 用户答案
            correct_answer: 正确答案
            grade: 年级 (用于调整讲解难度)
            stream: 是否使用流式输出

        Returns:
            如果stream=False，返回:
            {
                "success": bool,
                "explanation": str,  # AI解析内容
                "error": str         # 错误信息(如果有)
            }
            如果stream=True，返回生成器，逐块yield内容
        """
        if not self.client:
            return {
                "success": False,
                "explanation": "",
                "error": "AI服务未配置或初始化失败，请检查OPENAI_API_KEY配置"
            }

        try:
            # 构建Prompt
            system_prompt = self._build_system_prompt(grade)
            user_prompt = self._build_user_prompt(question, user_answer, correct_answer)

            logger.info(f"AI错题解析请求 - 题目: {question}, 学生答案: {user_answer}, 正确答案: {correct_answer}, 流式: {stream}")

            # 如果是流式输出，返回生成器
            if stream:
                return self._stream_explanation(system_prompt, user_prompt)

            # 非流式输出：调用OpenAI API
            response = self.client.chat.completions.create(
                model=settings.OPENAI_MODEL,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.7,
                max_tokens=500
            )

            explanation = response.choices[0].message.content.strip()
            logger.info(f"AI解析成功 - 长度: {len(explanation)} 字符")

            return {
                "success": True,
                "explanation": explanation,
                "error": ""
            }

        except APITimeoutError:
            logger.error("OpenAI API请求超时")
            return {
                "success": False,
                "explanation": "",
                "error": "AI服务响应超时，请稍后重试"
            }

        except APIError as e:
            logger.error(f"OpenAI API错误: {e}")
            return {
                "success": False,
                "explanation": "",
                "error": f"AI服务错误: {str(e)}"
            }

        except Exception as e:
            logger.error(f"AI错题解析失败: {e}")
            return {
                "success": False,
                "explanation": "",
                "error": f"解析失败: {str(e)}"
            }

    def _stream_explanation(self, system_prompt: str, user_prompt: str):
        """流式输出解析内容"""
        try:
            stream = self.client.chat.completions.create(
                model=settings.OPENAI_MODEL,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.7,
                max_tokens=500,
                stream=True
            )

            for chunk in stream:
                if chunk.choices[0].delta.content:
                    yield chunk.choices[0].delta.content

        except Exception as e:
            logger.error(f"流式输出失败: {e}")
            yield f"\n\n❌ 错误: {str(e)}"

    def _build_system_prompt(self, grade: str) -> str:
        """构建系统提示词"""
        grade_map = {
            "kindergarten": "幼儿园",
            "grade1": "一年级",
            "grade2": "二年级",
            "grade3": "三年级",
            "grade4": "四年级",
            "grade5": "五年级",
            "grade6": "六年级",
        }
        grade_name = grade_map.get(grade, "小学生")

        return f"""你是一位温柔耐心的数学老师，专门为{grade_name}学生讲解错题。

你的任务：
1. 分析学生的错误原因（如：计算错误、进位/退位错误、概念理解错误等）
2. 用简单易懂的语言讲解正确做法
3. 给出解题步骤（适合{grade_name}水平）
4. 鼓励学生，给予正面反馈

要求：
- 语言要简洁、友好，避免使用复杂术语
- 多用emoji表情符号，让讲解更生动（如：✓、💡、👉、🎯）
- 如果涉及进位/退位，要特别强调
- 讲解不超过200字
- 必须用中文回答"""

    def _build_user_prompt(self, question: str, user_answer: str, correct_answer: str) -> str:
        """构建用户提示词"""
        return f"""题目：{question} = ?
学生答案：{user_answer}（错误）
正确答案：{correct_answer}

请帮我分析错误原因，并讲解正确做法。"""


# 创建单例
ai_tutor = AITutor()
