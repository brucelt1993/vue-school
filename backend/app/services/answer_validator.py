"""
答案验证服务
"""
import re
from typing import Optional, Dict

class AnswerValidator:
    """答案验证器"""

    def validate(self, question: str, user_answer: str) -> Dict:
        """
        验证答案是否正确

        Args:
            question: 题目内容，如 "3 + 5" 或 "( ) + 5 = 10"
            user_answer: 用户答案

        Returns:
            验证结果字典
        """
        try:
            # 清理用户答案
            user_answer = user_answer.strip()
            if not user_answer:
                return {
                    "is_correct": False,
                    "correct_answer": None,
                    "error": "答案不能为空"
                }

            # 判断题目类型
            if "=" in question and "(" in question:
                # 填空题: ( ) + 5 = 10
                return self._validate_fill_blank(question, user_answer)
            else:
                # 普通题: 3 + 5
                return self._validate_normal(question, user_answer)

        except Exception as e:
            return {
                "is_correct": False,
                "correct_answer": None,
                "error": f"验证失败: {str(e)}"
            }

    def _validate_normal(self, question: str, user_answer: str) -> Dict:
        """验证普通题目"""
        try:
            # 计算正确答案
            correct_answer = self._calculate(question)
            if correct_answer is None:
                return {
                    "is_correct": False,
                    "correct_answer": None,
                    "error": "无法计算题目答案"
                }

            # 比较答案
            try:
                user_val = float(user_answer)
                is_correct = abs(user_val - correct_answer) < 0.001
            except ValueError:
                is_correct = False

            return {
                "is_correct": is_correct,
                "correct_answer": str(int(correct_answer) if correct_answer == int(correct_answer) else correct_answer),
                "user_answer": user_answer
            }

        except Exception as e:
            return {
                "is_correct": False,
                "correct_answer": None,
                "error": str(e)
            }

    def _validate_fill_blank(self, question: str, user_answer: str) -> Dict:
        """验证填空题"""
        try:
            # 解析填空题: ( ) + 5 = 10
            # 替换括号为用户答案
            equation = question.replace("(", "").replace(")", "").replace("=", "==")

            # 提取等式两边
            parts = question.split("=")
            if len(parts) != 2:
                return {
                    "is_correct": False,
                    "correct_answer": None,
                    "error": "题目格式错误"
                }

            left_part = parts[0].strip()
            right_value = float(parts[1].strip())

            # 将 ( ) 替换为用户答案并计算
            try:
                user_val = float(user_answer)
                # 替换括号内容
                left_expr = left_part.replace("(", "").replace(")", "")
                # 找到空白位置并替换
                if "+" in left_expr:
                    nums = left_expr.split("+")
                    if len(nums) == 2:
                        if nums[0].strip() == "":
                            # ( ) + 5 = 10 -> user_answer + 5 = 10
                            calc_result = user_val + float(nums[1].strip())
                        else:
                            # 5 + ( ) = 10 -> 5 + user_answer = 10
                            calc_result = float(nums[0].strip()) + user_val
                    else:
                        return {"is_correct": False, "correct_answer": None, "error": "题目格式错误"}
                elif "-" in left_expr:
                    nums = left_expr.split("-")
                    if len(nums) == 2:
                        if nums[0].strip() == "":
                            # ( ) - 5 = 10 -> user_answer - 5 = 10
                            calc_result = user_val - float(nums[1].strip())
                        else:
                            # 10 - ( ) = 5 -> 10 - user_answer = 5
                            calc_result = float(nums[0].strip()) - user_val
                    else:
                        return {"is_correct": False, "correct_answer": None, "error": "题目格式错误"}
                else:
                    return {"is_correct": False, "correct_answer": None, "error": "无法识别运算符"}

                is_correct = abs(calc_result - right_value) < 0.001

                # 如果错误,计算正确答案
                correct_answer = None
                if not is_correct:
                    if "+" in left_expr:
                        nums = left_expr.split("+")
                        if nums[0].strip() == "":
                            correct_answer = right_value - float(nums[1].strip())
                        else:
                            correct_answer = right_value - float(nums[0].strip())
                    elif "-" in left_expr:
                        nums = left_expr.split("-")
                        if nums[0].strip() == "":
                            correct_answer = right_value + float(nums[1].strip())
                        else:
                            correct_answer = float(nums[0].strip()) - right_value

                return {
                    "is_correct": is_correct,
                    "correct_answer": str(int(correct_answer)) if correct_answer and correct_answer == int(correct_answer) else str(correct_answer) if correct_answer else None,
                    "user_answer": user_answer
                }

            except ValueError:
                return {
                    "is_correct": False,
                    "correct_answer": None,
                    "error": "答案必须是数字"
                }

        except Exception as e:
            return {
                "is_correct": False,
                "correct_answer": None,
                "error": str(e)
            }

    def _calculate(self, expression: str) -> Optional[float]:
        """
        计算表达式结果
        支持: + - × ÷ * /
        """
        try:
            # 替换特殊符号
            expr = expression.replace("×", "*").replace("÷", "/")
            expr = expr.replace(" ", "")

            # 安全计算(只允许数字和基本运算符)
            if not re.match(r'^[\d+\-*/.()]+$', expr):
                return None

            result = eval(expr)
            return float(result)
        except:
            return None


# 创建单例
answer_validator = AnswerValidator()