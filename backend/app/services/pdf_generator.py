"""
PDF生成服务
"""
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.units import mm
from typing import List
from app.schemas.question import Question, QuestionConfig
from datetime import datetime
import os
from pathlib import Path

class PDFGenerator:
    """PDF生成器"""

    def __init__(self):
        # 注册中文字体(Windows自带)
        try:
            pdfmetrics.registerFont(TTFont('SimSun', 'C:/Windows/Fonts/simsun.ttc'))
            self.font_name = 'SimSun'
        except:
            # 如果找不到中文字体,使用Helvetica
            self.font_name = 'Helvetica'

    def generate(self, questions: List[Question], config: QuestionConfig) -> str:
        """
        生成PDF文件

        Args:
            questions: 题目列表
            config: 题目配置

        Returns:
            PDF文件路径
        """
        # 确保输出目录存在
        output_dir = Path("output/pdfs")
        output_dir.mkdir(parents=True, exist_ok=True)

        # 生成文件名
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"math_practice_{timestamp}.pdf"
        filepath = output_dir / filename

        # 创建PDF
        c = canvas.Canvas(str(filepath), pagesize=A4)
        width, height = A4

        # 设置标题
        c.setFont(self.font_name, 20)
        title = "数学练习题"
        c.drawCentredString(width / 2, height - 50, title)

        # 设置配置信息
        c.setFont(self.font_name, 12)
        config_text = self._get_config_text(config)
        c.drawString(50, height - 80, config_text)

        # 绘制分隔线
        c.line(50, height - 90, width - 50, height - 90)

        # 根据布局生成题目
        if config.layout == "compact":
            self._draw_compact_layout(c, questions, width, height)
        elif config.layout == "large_font":
            self._draw_large_font_layout(c, questions, width, height)
        else:
            self._draw_standard_layout(c, questions, width, height)

        # 保存PDF
        c.save()

        return str(filepath)

    def _get_config_text(self, config: QuestionConfig) -> str:
        """获取配置文本"""
        grade_map = {
            "kindergarten": "幼儿园",
            "grade1": "一年级",
            "grade2": "二年级",
            "grade3": "三年级"
        }
        operation_map = {
            "addition": "加法",
            "subtraction": "减法",
            "addition_subtraction": "加减混合",
            "multiplication": "乘法",
            "division": "除法",
            "mixed": "混合运算"
        }
        range_map = {
            "within5": "5以内",
            "within10": "10以内",
            "within20": "20以内",
            "within50": "50以内",
            "within100": "100以内",
            "within1000": "1000以内"
        }

        return f"{grade_map.get(config.grade, config.grade)} | {operation_map.get(config.operation_type, config.operation_type)} | {range_map.get(config.number_range, config.number_range)} | 共{config.total_questions}题"

    def _draw_standard_layout(self, c, questions: List[Question], width, height):
        """标准布局: 每行4题"""
        c.setFont(self.font_name, 14)

        x_start = 50
        y_start = height - 120
        x_spacing = (width - 100) / 4
        y_spacing = 40

        for i, q in enumerate(questions):
            row = i // 4
            col = i % 4

            x = x_start + col * x_spacing
            y = y_start - row * y_spacing

            # 换页
            if y < 100:
                c.showPage()
                c.setFont(self.font_name, 14)
                y = height - 50
                y_start = height - 50
                row = 0

            # 绘制题目
            text = f"{q.index}. {q.content} ="
            c.drawString(x, y, text)

            # 绘制答题框
            c.rect(x + 100, y - 5, 60, 20, stroke=1, fill=0)

    def _draw_compact_layout(self, c, questions: List[Question], width, height):
        """紧凑布局: 每行5题"""
        c.setFont(self.font_name, 12)

        x_start = 40
        y_start = height - 120
        x_spacing = (width - 80) / 5
        y_spacing = 35

        for i, q in enumerate(questions):
            row = i // 5
            col = i % 5

            x = x_start + col * x_spacing
            y = y_start - row * y_spacing

            if y < 80:
                c.showPage()
                c.setFont(self.font_name, 12)
                y = height - 50
                y_start = height - 50
                row = 0

            text = f"{q.index}. {q.content} ="
            c.drawString(x, y, text)
            c.rect(x + 80, y - 5, 50, 18, stroke=1, fill=0)

    def _draw_large_font_layout(self, c, questions: List[Question], width, height):
        """大字体布局: 每行3题"""
        c.setFont(self.font_name, 16)

        x_start = 60
        y_start = height - 120
        x_spacing = (width - 120) / 3
        y_spacing = 50

        for i, q in enumerate(questions):
            row = i // 3
            col = i % 3

            x = x_start + col * x_spacing
            y = y_start - row * y_spacing

            if y < 100:
                c.showPage()
                c.setFont(self.font_name, 16)
                y = height - 50
                y_start = height - 50
                row = 0

            text = f"{q.index}. {q.content} ="
            c.drawString(x, y, text)
            c.rect(x + 110, y - 5, 70, 25, stroke=1, fill=0)

    def generate_teacher_paper(self, paper_data: dict, questions: List[dict]) -> str:
        """
        生成教师试卷PDF

        Args:
            paper_data: 试卷基本信息
            questions: 题目列表

        Returns:
            PDF文件路径
        """
        # 确保输出目录存在
        output_dir = Path("data/pdfs")
        output_dir.mkdir(parents=True, exist_ok=True)

        # 生成文件名
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"paper_{paper_data.get('id', 0)}_{timestamp}.pdf"
        filepath = output_dir / filename

        # 创建PDF
        c = canvas.Canvas(str(filepath), pagesize=A4)
        width, height = A4

        # 标题
        c.setFont(self.font_name, 22)
        title = paper_data.get('title', '数学试卷')
        c.drawCentredString(width / 2, height - 40, title)

        # 基本信息
        c.setFont(self.font_name, 11)
        y_pos = height - 70

        info_lines = [
            f"年级：{paper_data.get('grade', '')}    总分：{paper_data.get('total_score', 100)}分    题数：{paper_data.get('total_questions', 0)}题",
            f"知识点：{paper_data.get('knowledge_points', '')}"
        ]

        if paper_data.get('description'):
            info_lines.append(f"说明：{paper_data.get('description', '')}")

        for line in info_lines:
            c.drawString(50, y_pos, line)
            y_pos -= 20

        # 分隔线
        c.line(50, y_pos - 5, width - 50, y_pos - 5)
        y_pos -= 25

        # 题目部分
        c.setFont(self.font_name, 12)

        for q in questions:
            # 检查是否需要换页
            if y_pos < 100:
                c.showPage()
                c.setFont(self.font_name, 12)
                y_pos = height - 50

            # 题号和分值
            question_header = f"{q.get('question_number', 0)}. ({q.get('score', 5)}分)"
            c.setFont(self.font_name, 11)
            c.drawString(50, y_pos, question_header)
            y_pos -= 20

            # 题目内容
            content = q.get('question_content', '')
            # 处理长文本换行
            lines = self._wrap_text(content, width - 120)
            c.setFont(self.font_name, 12)
            for line in lines:
                if y_pos < 80:
                    c.showPage()
                    c.setFont(self.font_name, 12)
                    y_pos = height - 50
                c.drawString(70, y_pos, line)
                y_pos -= 18

            # 答题空间
            y_pos -= 5
            c.line(70, y_pos, width - 70, y_pos)
            y_pos -= 30

        # 新页面 - 答案和解析
        c.showPage()
        c.setFont(self.font_name, 20)
        c.drawCentredString(width / 2, height - 40, "参考答案与解析")

        c.line(50, height - 50, width - 50, height - 50)
        y_pos = height - 80

        for q in questions:
            if y_pos < 100:
                c.showPage()
                c.setFont(self.font_name, 12)
                y_pos = height - 50

            # 题号
            c.setFont(self.font_name, 11)
            c.drawString(50, y_pos, f"{q.get('question_number', 0)}.")
            y_pos -= 20

            # 答案
            c.setFont(self.font_name, 12)
            answer_text = f"答案：{q.get('answer', '')}"
            c.drawString(70, y_pos, answer_text)
            y_pos -= 20

            # 解析
            if q.get('explanation'):
                explanation = q.get('explanation', '')
                lines = self._wrap_text(f"解析：{explanation}", width - 120)
                for line in lines:
                    if y_pos < 60:
                        c.showPage()
                        c.setFont(self.font_name, 12)
                        y_pos = height - 50
                    c.drawString(70, y_pos, line)
                    y_pos -= 18

            y_pos -= 15

        # 保存PDF
        c.save()

        return str(filepath)

    def _wrap_text(self, text: str, max_width: float) -> List[str]:
        """
        文本换行处理

        Args:
            text: 要处理的文本
            max_width: 最大宽度（像素）

        Returns:
            文本行列表
        """
        lines = []
        current_line = ""

        # 简单的按字符数换行（每行约30个字符）
        chars_per_line = 45

        for i in range(0, len(text), chars_per_line):
            lines.append(text[i:i + chars_per_line])

        return lines if lines else [text]


# 创建单例
pdf_generator = PDFGenerator()