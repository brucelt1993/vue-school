"""
作业批改服务 - 使用OpenAI Vision API识别和批改作业
"""
import base64
import json
import logging
from typing import Dict, List, Any, Optional
from openai import OpenAI
from app.core.config import settings

logger = logging.getLogger(__name__)


class HomeworkChecker:
    """作业批改服务"""

    def __init__(self):
        """初始化OpenAI客户端"""
        self.client = OpenAI(
            api_key=settings.OPENAI_API_KEY,
            base_url=settings.OPENAI_BASE_URL,
            timeout=settings.OPENAI_TIMEOUT
        )
        self.model = "gpt-4o"  # 使用Vision模型

    def encode_image(self, image_path: str) -> str:
        """将图片编码为base64"""
        try:
            with open(image_path, "rb") as image_file:
                return base64.b64encode(image_file.read()).decode('utf-8')
        except Exception as e:
            logger.error(f"图片编码失败: {str(e)}")
            raise ValueError(f"图片编码失败: {str(e)}")

    async def recognize_homework(self, image_path: str) -> Dict[str, Any]:
        """
        识别作业图片中的题目和答案

        Args:
            image_path: 图片路径(本地路径或URL)

        Returns:
            识别结果字典，包含题目列表
        """
        try:
            logger.info(f"开始识别作业: {image_path}")

            # 判断是本地文件还是URL
            if image_path.startswith(('http://', 'https://')):
                image_url = image_path
            else:
                # 本地文件,编码为base64
                base64_image = self.encode_image(image_path)
                image_url = f"data:image/jpeg;base64,{base64_image}"

            # 构造识别提示词
            prompt = """请识别图片中的数学口算题目和学生的答案。

要求:
1. 仔细识别每道题目的算式和学生写的答案
2. 如果某题没有作答,答案字段填 null
3. 按题目顺序返回结果
4. 只识别四则运算口算题

请以以下JSON格式返回:
{
    "questions": [
        {
            "index": 1,
            "question": "12 + 8",
            "student_answer": "20"
        },
        {
            "index": 2,
            "question": "25 - 13",
            "student_answer": "12"
        }
    ]
}

请直接返回JSON,不要包含其他文字。"""

            # 调用OpenAI Vision API
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {"type": "text", "text": prompt},
                            {"type": "image_url", "image_url": {"url": image_url}}
                        ]
                    }
                ],
                max_tokens=2000,
                temperature=0.1  # 降低温度以获得更稳定的结果
            )

            # 解析AI响应
            content = response.choices[0].message.content.strip()

            # 去除可能的markdown代码块标记
            if content.startswith("```json"):
                content = content[7:]
            if content.startswith("```"):
                content = content[3:]
            if content.endswith("```"):
                content = content[:-3]
            content = content.strip()

            result = json.loads(content)
            logger.info(f"识别成功,共识别 {len(result.get('questions', []))} 道题目")

            return result

        except json.JSONDecodeError as e:
            logger.error(f"JSON解析失败: {str(e)}, 内容: {content}")
            raise ValueError(f"AI返回格式错误,无法解析JSON: {str(e)}")
        except Exception as e:
            logger.error(f"作业识别失败: {str(e)}")
            raise ValueError(f"作业识别失败: {str(e)}")

    def calculate_answer(self, question: str) -> Optional[str]:
        """
        计算题目的正确答案

        Args:
            question: 题目算式,如 "12 + 8"

        Returns:
            正确答案字符串
        """
        try:
            # 清理题目格式
            question = question.strip().replace('=', '').replace('?', '')

            # 安全计算(仅支持基本四则运算)
            allowed_chars = set('0123456789+-*/() .')
            if not all(c in allowed_chars for c in question):
                logger.warning(f"题目包含不支持的字符: {question}")
                return None

            # 计算结果
            result = eval(question)

            # 格式化结果(处理小数和整数)
            if isinstance(result, float):
                if result.is_integer():
                    return str(int(result))
                return f"{result:.2f}"
            return str(result)

        except Exception as e:
            logger.error(f"计算答案失败: {question}, 错误: {str(e)}")
            return None

    async def explain_question(self, question: str, student_answer: str, correct_answer: str) -> str:
        """
        生成错题讲解

        Args:
            question: 题目内容
            student_answer: 学生答案
            correct_answer: 正确答案

        Returns:
            AI讲解内容
        """
        try:
            prompt = f"""题目: {question}
学生答案: {student_answer}
正确答案: {correct_answer}

请为小学生讲解这道题为什么错了,应该怎么做。
要求:
1. 语言简单易懂,适合小学生
2. 指出错误原因
3. 给出正确的解题步骤
4. 不超过100字"""

            response = self.client.chat.completions.create(
                model=settings.OPENAI_MODEL,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=300,
                temperature=0.7
            )

            explanation = response.choices[0].message.content.strip()
            logger.info(f"生成讲解成功: {question}")

            return explanation

        except Exception as e:
            logger.error(f"生成讲解失败: {str(e)}")
            return "讲解生成失败,请稍后重试"

    async def generate_feedback(
        self,
        total_questions: int,
        correct_count: int,
        wrong_count: int
    ) -> str:
        """
        生成AI总体评价

        Args:
            total_questions: 总题数
            correct_count: 正确题数
            wrong_count: 错误题数

        Returns:
            AI评价内容
        """
        try:
            accuracy = (correct_count / total_questions * 100) if total_questions > 0 else 0

            prompt = f"""作为一名小学数学老师,请对学生的作业进行评价:
- 总题数: {total_questions}
- 正确: {correct_count}
- 错误: {wrong_count}
- 正确率: {accuracy:.1f}%

要求:
1. 给予鼓励和肯定
2. 指出需要改进的地方
3. 提供学习建议
4. 语言亲切友好,适合小学生
5. 不超过150字"""

            response = self.client.chat.completions.create(
                model=settings.OPENAI_MODEL,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=400,
                temperature=0.8
            )

            feedback = response.choices[0].message.content.strip()
            logger.info("生成总体评价成功")

            return feedback

        except Exception as e:
            logger.error(f"生成评价失败: {str(e)}")
            return "批改完成!继续努力哦!"

    async def check_homework(self, image_path: str) -> Dict[str, Any]:
        """
        完整的作业批改流程

        Args:
            image_path: 作业图片路径

        Returns:
            完整的批改结果
        """
        # 1. 识别题目和答案
        recognition_result = await self.recognize_homework(image_path)
        questions_data = recognition_result.get('questions', [])

        if not questions_data:
            raise ValueError("未识别到任何题目")

        # 2. 批改每道题
        checked_questions = []
        correct_count = 0
        wrong_count = 0

        for q in questions_data:
            question_content = q.get('question', '')
            student_answer = q.get('student_answer')

            # 计算正确答案
            correct_answer = self.calculate_answer(question_content)

            if correct_answer is None:
                logger.warning(f"无法计算答案: {question_content}")
                continue

            # 判断对错
            is_correct = 0  # 0=未作答, 1=正确, 2=错误
            explanation = None

            if student_answer is None or student_answer == "":
                is_correct = 0
            elif str(student_answer).strip() == str(correct_answer).strip():
                is_correct = 1
                correct_count += 1
            else:
                is_correct = 2
                wrong_count += 1
                # 生成错题讲解
                explanation = await self.explain_question(
                    question_content,
                    student_answer,
                    correct_answer
                )

            checked_questions.append({
                'question_index': q.get('index', len(checked_questions) + 1),
                'question_content': question_content,
                'student_answer': student_answer,
                'correct_answer': correct_answer,
                'is_correct': is_correct,
                'explanation': explanation
            })

        # 3. 计算得分
        total_questions = len(checked_questions)
        score = int((correct_count / total_questions * 100)) if total_questions > 0 else 0

        # 4. 生成总体评价
        feedback = await self.generate_feedback(total_questions, correct_count, wrong_count)

        return {
            'total_questions': total_questions,
            'correct_count': correct_count,
            'wrong_count': wrong_count,
            'score': score,
            'ai_feedback': feedback,
            'questions': checked_questions
        }


# 创建全局实例
homework_checker = HomeworkChecker()
