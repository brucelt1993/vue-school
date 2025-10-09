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

    def recommend_practice(self, wrong_questions: list, grade: str = "grade1"):
        """
        基于错题分析，推荐针对性练习

        Args:
            wrong_questions: 错题列表，每项包含 {question_content, wrong_count, correct_answer, wrong_answer}
            grade: 年级

        Returns:
            {
                "success": bool,
                "recommendations": [
                    {
                        "weakness_type": str,  # 薄弱点类型
                        "description": str,     # 问题描述
                        "practice_config": {    # 推荐的练习配置
                            "question_type": str,
                            "difficulty": str,
                            "count": int
                        },
                        "reason": str          # 推荐理由
                    }
                ],
                "error": str
            }
        """
        if not self.client:
            return {
                "success": False,
                "recommendations": [],
                "error": "AI服务未配置或初始化失败"
            }

        try:
            # 构建错题分析提示词
            system_prompt = self._build_recommendation_system_prompt(grade)
            user_prompt = self._build_recommendation_user_prompt(wrong_questions)

            logger.info(f"AI智能推荐请求 - 错题数量: {len(wrong_questions)}, 年级: {grade}")

            # 调用OpenAI API
            response = self.client.chat.completions.create(
                model=settings.OPENAI_MODEL,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.7,
                max_tokens=1000
            )

            recommendation_text = response.choices[0].message.content.strip()
            logger.info(f"AI推荐成功 - 长度: {len(recommendation_text)} 字符")

            # 解析AI返回的推荐内容
            recommendations = self._parse_recommendations(recommendation_text)

            return {
                "success": True,
                "recommendations": recommendations,
                "summary": recommendation_text,
                "error": ""
            }

        except Exception as e:
            logger.error(f"AI智能推荐失败: {e}")
            return {
                "success": False,
                "recommendations": [],
                "error": f"推荐失败: {str(e)}"
            }

    def _build_recommendation_system_prompt(self, grade: str) -> str:
        """构建推荐系统提示词"""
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

        return f"""你是一位经验丰富的数学教师，擅长分析学生的错题并给出针对性的练习建议。

你的任务：
1. 分析学生的错题，识别薄弱点（如：加法进位、减法退位、乘法口诀、除法理解等）
2. 为每个薄弱点推荐针对性的练习
3. 给出具体的练习配置建议

学生年级：{grade_name}

请按以下JSON格式返回推荐结果（必须是有效的JSON）：
{{
  "weaknesses": [
    {{
      "type": "薄弱点类型（如：加法进位）",
      "description": "问题描述（简短，50字内）",
      "question_type": "addition/subtraction/multiplication/division/mixed",
      "difficulty": "within10/within20/within100/within1000",
      "count": 10,
      "reason": "推荐理由（简短，50字内）"
    }}
  ],
  "overall_suggestion": "总体学习建议（100字内）"
}}

要求：
- 最多推荐3个薄弱点
- 推荐的练习要循序渐进，从简单到复杂
- 语言要简洁、专业
- 必须返回有效的JSON格式"""

    def _build_recommendation_user_prompt(self, wrong_questions: list) -> str:
        """构建推荐用户提示词"""
        # 统计错题信息
        question_summary = []
        for wq in wrong_questions[:10]:  # 最多分析前10道错题
            question_summary.append(
                f"题目: {wq['question_content']}, "
                f"正确答案: {wq['correct_answer']}, "
                f"学生答案: {wq['wrong_answer']}, "
                f"错误次数: {wq['wrong_count']}"
            )

        summary_text = "\n".join(question_summary)

        return f"""学生最近的错题记录：

{summary_text}

请分析这些错题，识别学生的薄弱点，并推荐针对性的练习。"""

    def _parse_recommendations(self, recommendation_text: str) -> list:
        """解析AI返回的推荐内容"""
        import json
        import re

        try:
            # 尝试提取JSON部分
            json_match = re.search(r'\{[\s\S]*\}', recommendation_text)
            if json_match:
                json_str = json_match.group(0)
                data = json.loads(json_str)

                recommendations = []
                for weakness in data.get("weaknesses", []):
                    recommendations.append({
                        "weakness_type": weakness.get("type", ""),
                        "description": weakness.get("description", ""),
                        "practice_config": {
                            "question_type": weakness.get("question_type", "addition"),
                            "difficulty": weakness.get("difficulty", "within20"),
                            "count": weakness.get("count", 10)
                        },
                        "reason": weakness.get("reason", "")
                    })

                return recommendations
            else:
                # 如果无法解析JSON，返回空列表
                logger.warning("无法从AI响应中提取JSON格式的推荐")
                return []

        except Exception as e:
            logger.error(f"解析推荐内容失败: {e}")
            return []


# 创建单例
ai_tutor = AITutor()
