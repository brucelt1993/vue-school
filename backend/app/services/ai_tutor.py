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

    def generate_learning_report(
        self,
        period: str,
        practices: list,
        wrong_questions: list,
        grade: str = "grade1"
    ):
        """
        生成学习报告

        Args:
            period: 报告周期 (week/month)
            practices: 练习记录列表
            wrong_questions: 错题列表
            grade: 年级

        Returns:
            {
                "success": bool,
                "report_content": str,  # Markdown格式的报告内容
                "strengths": list,      # 优势知识点
                "weaknesses": list,     # 薄弱环节
                "suggestions": list,    # 学习建议
                "error": str
            }
        """
        if not self.client:
            return {
                "success": False,
                "report_content": "",
                "strengths": [],
                "weaknesses": [],
                "suggestions": [],
                "error": "AI服务未配置或初始化失败"
            }

        try:
            # 构建报告生成提示词
            system_prompt = self._build_report_system_prompt(grade, period)
            user_prompt = self._build_report_user_prompt(practices, wrong_questions, period)

            logger.info(f"AI学习报告生成请求 - 周期: {period}, 练习数: {len(practices)}, 错题数: {len(wrong_questions)}")

            # 调用OpenAI API
            response = self.client.chat.completions.create(
                model=settings.OPENAI_MODEL,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.7,
                max_tokens=2000
            )

            report_text = response.choices[0].message.content.strip()
            logger.info(f"AI报告生成成功 - 长度: {len(report_text)} 字符")

            # 解析报告内容
            parsed_data = self._parse_report_content(report_text)

            return {
                "success": True,
                "report_content": report_text,
                "strengths": parsed_data.get("strengths", []),
                "weaknesses": parsed_data.get("weaknesses", []),
                "suggestions": parsed_data.get("suggestions", []),
                "error": ""
            }

        except Exception as e:
            logger.error(f"AI学习报告生成失败: {e}")
            return {
                "success": False,
                "report_content": "",
                "strengths": [],
                "weaknesses": [],
                "suggestions": [],
                "error": f"报告生成失败: {str(e)}"
            }

    def _build_report_system_prompt(self, grade: str, period: str) -> str:
        """构建报告生成系统提示词"""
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
        period_name = "本周" if period == "week" else "本月"

        return f"""你是一位经验丰富的数学教师，擅长分析学生的学习数据并生成详细的学习报告。

你的任务：
1. 分析学生{period_name}的练习数据和错题情况
2. 识别学生的优势知识点和薄弱环节
3. 分析学习趋势和进步情况
4. 提供个性化的学习建议

学生年级：{grade_name}

请按以下Markdown格式生成报告：

# {period_name}学习报告

## 📊 练习统计
[总结练习次数、题目数、正确率、用时等数据]

## 📈 进步趋势分析
[分析学习趋势，对比之前的表现，指出进步的地方]

## 💪 优势知识点
[列出学生掌握较好的知识点，给予鼓励]

## ⚠️ 薄弱环节
[指出需要加强的知识点，分析错误原因]

## 🎯 学习建议
[提供3-5条具体的学习建议，包括练习方向、学习方法等]

要求：
- 语言要温和、鼓励，避免批评
- 数据分析要准确、客观
- 建议要具体、可操作
- 使用emoji让报告更生动
- 报告长度控制在800-1200字
- 必须用中文"""

    def _build_report_user_prompt(self, practices: list, wrong_questions: list, period: str) -> str:
        """构建报告生成用户提示词"""
        period_name = "本周" if period == "week" else "本月"

        # 统计练习数据
        total_practices = len(practices)
        total_questions = sum(p.get("total_questions", 0) for p in practices)
        correct_count = sum(p.get("correct_count", 0) for p in practices)
        total_time = sum(p.get("time_spent", 0) for p in practices)
        accuracy = int((correct_count / total_questions * 100)) if total_questions > 0 else 0

        # 统计错题信息
        wrong_summary = []
        for wq in wrong_questions[:10]:  # 最多分析前10道错题
            wrong_summary.append(
                f"- {wq.get('question_content')}: 错误{wq.get('wrong_count')}次"
            )
        wrong_text = "\n".join(wrong_summary) if wrong_summary else "无错题记录"

        # 按日期统计练习趋势
        practice_dates = {}
        for p in practices:
            date = p.get("created_at", "")[:10]  # 取日期部分
            if date:
                practice_dates[date] = practice_dates.get(date, 0) + 1

        trend_text = "\n".join([f"- {date}: {count}次" for date, count in sorted(practice_dates.items())])

        return f"""学生{period_name}的学习数据：

## 练习统计
- 总练习次数: {total_practices}次
- 总题目数: {total_questions}题
- 正确题数: {correct_count}题
- 准确率: {accuracy}%
- 总用时: {total_time // 60}分钟

## 练习趋势
{trend_text if trend_text else "暂无趋势数据"}

## 错题记录
{wrong_text}

请基于以上数据生成一份详细的学习报告。"""

    def _parse_report_content(self, report_text: str) -> dict:
        """解析报告内容，提取结构化数据"""
        import re

        result = {
            "strengths": [],
            "weaknesses": [],
            "suggestions": []
        }

        try:
            # 提取优势知识点
            strengths_match = re.search(r'## 💪 优势知识点\s*(.*?)(?=##|\Z)', report_text, re.DOTALL)
            if strengths_match:
                strengths_text = strengths_match.group(1).strip()
                # 提取列表项
                strength_items = re.findall(r'[-•]\s*([^\n]+)', strengths_text)
                result["strengths"] = [{"type": "优势", "description": item.strip(), "accuracy": 90} for item in strength_items[:3]]

            # 提取薄弱环节
            weaknesses_match = re.search(r'## ⚠️ 薄弱环节\s*(.*?)(?=##|\Z)', report_text, re.DOTALL)
            if weaknesses_match:
                weaknesses_text = weaknesses_match.group(1).strip()
                weakness_items = re.findall(r'[-•]\s*([^\n]+)', weaknesses_text)
                result["weaknesses"] = [{"type": "薄弱点", "description": item.strip(), "count": 5} for item in weakness_items[:3]]

            # 提取学习建议
            suggestions_match = re.search(r'## 🎯 学习建议\s*(.*?)(?=##|\Z)', report_text, re.DOTALL)
            if suggestions_match:
                suggestions_text = suggestions_match.group(1).strip()
                suggestion_items = re.findall(r'[-•]\s*([^\n]+)', suggestions_text)
                result["suggestions"] = [{"title": f"建议{i+1}", "content": item.strip()} for i, item in enumerate(suggestion_items[:5])]

        except Exception as e:
            logger.error(f"解析报告内容失败: {e}")

        return result


# 创建单例
ai_tutor = AITutor()
