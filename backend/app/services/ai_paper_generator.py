"""
AI试卷生成服务
"""
import json
import logging
from typing import List, Dict, Any, Optional
from openai import OpenAI
from app.core.config import settings

logger = logging.getLogger(__name__)


class AIPaperGenerator:
    """AI试卷生成服务"""

    def __init__(self):
        """初始化OpenAI客户端"""
        self.client = OpenAI(
            api_key=settings.OPENAI_API_KEY,
            base_url=settings.OPENAI_BASE_URL,
            timeout=settings.OPENAI_TIMEOUT
        )
        self.model = settings.OPENAI_MODEL

    def generate_paper(
        self,
        knowledge_points: str,
        grade: str,
        total_questions: int = 20,
        difficulty: str = "medium",
        difficulty_distribution: Optional[Dict[str, int]] = None
    ) -> Dict[str, Any]:
        """
        生成试卷

        Args:
            knowledge_points: 知识点（逗号分隔）
            grade: 年级
            total_questions: 总题数
            difficulty: 试卷整体难度（easy/medium/hard）
            difficulty_distribution: 难度分布配置

        Returns:
            生成的试卷数据
        """
        try:
            # 默认难度分布
            if not difficulty_distribution:
                difficulty_distribution = {
                    "easy": 30,
                    "medium": 50,
                    "hard": 20
                }

            # 计算各难度题目数量
            easy_count = int(total_questions * difficulty_distribution.get("easy", 30) / 100)
            medium_count = int(total_questions * difficulty_distribution.get("medium", 50) / 100)
            hard_count = total_questions - easy_count - medium_count

            # 构建提示词
            prompt = f"""请根据以下要求生成一份小学数学试卷：

年级：{grade}
知识点：{knowledge_points}
总题数：{total_questions}题
整体难度：{difficulty}

难度分布：
- 简单题：{easy_count}题
- 中等题：{medium_count}题
- 困难题：{hard_count}题

要求：
1. 题目类型包括：计算题、应用题、填空题
2. 每道题目必须包含：题号、题目类型、题目内容、答案、详细解析
3. 题目难度要符合年级水平
4. 计算题要包含四则运算
5. 应用题要贴近生活实际
6. 解析要详细，适合小学生理解

请以以下JSON格式返回：
{{
    "questions": [
        {{
            "number": 1,
            "type": "计算题",
            "content": "12 + 8 = ?",
            "answer": "20",
            "explanation": "这是一道简单的加法题。12加8等于20。",
            "difficulty": "easy",
            "score": 5
        }},
        {{
            "number": 2,
            "type": "应用题",
            "content": "小明有15个苹果，小红有12个苹果，他们一共有多少个苹果？",
            "answer": "27个",
            "explanation": "这是一道加法应用题。小明的苹果数加上小红的苹果数：15 + 12 = 27个。",
            "difficulty": "medium",
            "score": 8
        }}
    ]
}}

请直接返回JSON，不要包含其他文字。"""

            logger.info(f"开始生成试卷，知识点：{knowledge_points}，年级：{grade}")

            # 调用OpenAI API
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": "你是一个专业的小学数学教师，擅长出题和编写试卷。"
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                max_tokens=4000,
                temperature=0.7
            )

            # 解析AI响应
            content = response.choices[0].message.content.strip()

            # 移除可能的markdown代码块标记
            if content.startswith("```json"):
                content = content[7:]
            if content.startswith("```"):
                content = content[3:]
            if content.endswith("```"):
                content = content[:-3]

            content = content.strip()

            # 解析JSON
            try:
                result = json.loads(content)
                logger.info(f"试卷生成成功，共{len(result.get('questions', []))}题")
                return result
            except json.JSONDecodeError as e:
                logger.error(f"JSON解析失败: {str(e)}")
                logger.error(f"AI返回内容: {content}")
                raise ValueError(f"AI返回格式错误: {str(e)}")

        except Exception as e:
            logger.error(f"生成试卷失败: {str(e)}")
            raise ValueError(f"生成试卷失败: {str(e)}")

    def regenerate_question(
        self,
        question_number: int,
        knowledge_point: str,
        grade: str,
        difficulty: str,
        question_type: str
    ) -> Dict[str, Any]:
        """
        重新生成单道题目

        Args:
            question_number: 题号
            knowledge_point: 知识点
            grade: 年级
            difficulty: 难度
            question_type: 题目类型

        Returns:
            生成的题目数据
        """
        try:
            prompt = f"""请生成一道小学数学题目：

年级：{grade}
知识点：{knowledge_point}
题目类型：{question_type}
难度：{difficulty}

要求：
1. 题目要符合年级水平
2. 必须包含详细的答案和解析
3. 解析要适合小学生理解

请以以下JSON格式返回：
{{
    "number": {question_number},
    "type": "{question_type}",
    "content": "题目内容",
    "answer": "答案",
    "explanation": "详细解析",
    "difficulty": "{difficulty}",
    "score": 5
}}

请直接返回JSON，不要包含其他文字。"""

            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": "你是一个专业的小学数学教师，擅长出题。"
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                max_tokens=500,
                temperature=0.7
            )

            content = response.choices[0].message.content.strip()

            # 移除markdown标记
            if content.startswith("```json"):
                content = content[7:]
            if content.startswith("```"):
                content = content[3:]
            if content.endswith("```"):
                content = content[:-3]

            content = content.strip()

            result = json.loads(content)
            return result

        except Exception as e:
            logger.error(f"重新生成题目失败: {str(e)}")
            raise ValueError(f"重新生成题目失败: {str(e)}")


# 创建全局实例
ai_paper_generator = AIPaperGenerator()
