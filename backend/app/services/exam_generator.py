"""
试卷生成服务
"""
import os
from pathlib import Path
from datetime import datetime
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.units import mm
from app.schemas.exam import ExamConfig, ExamSection
from app.schemas.question import Question, QuestionConfig
from app.services.question_generator import question_generator


class ExamGenerator:
    """试卷生成器"""

    def __init__(self):
        self.font_name = "SimSun"
        self._register_fonts()

    def _register_fonts(self):
        """注册中文字体"""
        try:
            font_path = Path("C:/Windows/Fonts/simsun.ttc")
            if font_path.exists():
                pdfmetrics.registerFont(TTFont(self.font_name, str(font_path)))
        except Exception as e:
            print(f"字体注册失败: {e}")
            self.font_name = "Helvetica"

    def generate_questions(self, config: ExamConfig) -> list[Question]:
        """
        根据配置生成试卷题目
        """
        all_questions = []
        question_index = 1

        for section in config.sections:
            # 构建题目生成配置
            question_config = QuestionConfig(
                grade=config.grade,
                operation_type=section.operation_type,
                number_range=section.number_range,
                total_questions=section.total_questions,
                question_format=section.question_format,
                special_practice=section.special_practice if section.special_practice else "none"
            )

            # 生成题目
            questions = question_generator.generate(question_config)

            # 设置题号和所属题型
            for q in questions:
                q.index = question_index
                q.section_title = section.title
                q.score = section.score_per_question
                question_index += 1
                all_questions.append(q)

        return all_questions

    def generate_pdf(self, config: ExamConfig, questions: list[Question], filename: str = None) -> str:
        """
        生成试卷PDF

        Args:
            config: 试卷配置
            questions: 题目列表
            filename: 文件名(可选)

        Returns:
            生成的PDF文件路径
        """
        # 创建输出目录
        output_dir = Path("outputs/exams")
        output_dir.mkdir(parents=True, exist_ok=True)

        # 生成文件名
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"exam_{config.grade}_{timestamp}.pdf"

        filepath = output_dir / filename

        # 创建PDF
        c = canvas.Canvas(str(filepath), pagesize=A4)
        width, height = A4

        # 根据layout_type选择不同的绘制方法
        layout_type = getattr(config, 'layout_type', 'single')

        if layout_type == 'double':
            self._draw_exam_double_column(c, width, height, config, questions)
        elif layout_type == 'compact':
            self._draw_exam_compact(c, width, height, config, questions)
        else:  # single
            self._draw_exam_single_column(c, width, height, config, questions)

        c.save()
        return str(filepath)

    def _draw_exam_header(self, c: canvas.Canvas, width: float, height: float, config: ExamConfig, compact: bool = False):
        """绘制试卷头部"""
        if compact:
            # 紧凑型头部
            c.setFont(self.font_name, 16)
            title = config.title
            c.drawCentredString(width / 2, height - 25, title)

            c.setFont(self.font_name, 9)
            info_y = height - 42
            c.drawString(40, info_y, f"年级:{self._get_grade_name(config.grade)} 总分:{config.total_score}分 时间:{config.duration}分钟 日期:{datetime.now().strftime('%Y-%m-%d')}")

            info_y -= 18
            c.drawString(40, info_y, "姓名:_________ 班级:_________ 得分:_________")

            # 分隔线
            c.line(30, info_y - 10, width - 30, info_y - 10)
            return info_y - 10
        else:
            # 标准头部
            c.setFont(self.font_name, 18)
            title = config.title
            c.drawCentredString(width / 2, height - 40, title)

            c.setFont(self.font_name, 10)
            info_y = height - 65
            c.drawString(50, info_y, f"年级: {self._get_grade_name(config.grade)}")
            c.drawString(200, info_y, f"总分: {config.total_score}分")
            c.drawString(320, info_y, f"时间: {config.duration}分钟")
            c.drawString(450, info_y, f"日期: {datetime.now().strftime('%Y-%m-%d')}")

            # 学生信息栏
            info_y -= 30
            c.drawString(50, info_y, "姓名:_______________")
            c.drawString(250, info_y, "班级:_______________")
            c.drawString(450, info_y, "得分:_______________")

            # 分隔线
            c.line(40, info_y - 15, width - 40, info_y - 15)
            return info_y - 15

    def _draw_exam_single_column(self, c: canvas.Canvas, width: float, height: float,
                                 config: ExamConfig, questions: list[Question]):
        """单列排版(优化后更紧凑)"""
        header_bottom = self._draw_exam_header(c, width, height, config, compact=False)
        current_y = header_bottom - 20
        current_section = None
        margin_left = 50
        line_height = 18  # 减小行高
        questions_per_row = 2  # 每行2题

        question_idx = 0
        while question_idx < len(questions):
            question = questions[question_idx]

            # 检查是否需要换页
            if current_y < 80:
                c.showPage()
                current_y = height - 40
                c.setFont(self.font_name, 10)

            # 绘制题型标题
            if current_section != question.section_title:
                current_section = question.section_title
                c.setFont(self.font_name, 11)
                current_y -= 15
                section_info = f"{current_section} (每题{question.score}分)"
                c.drawString(margin_left, current_y, section_info)
                current_y -= 18
                c.setFont(self.font_name, 9)

            # 双列布局
            questions_in_row = []
            for i in range(questions_per_row):
                if question_idx + i < len(questions):
                    q = questions[question_idx + i]
                    if q.section_title == current_section:
                        questions_in_row.append(q)
                    else:
                        break

            if questions_in_row:
                col_width = (width - 2 * margin_left) / questions_per_row
                for i, q in enumerate(questions_in_row):
                    x_pos = margin_left + i * col_width
                    question_text = f"{q.content} = ______"
                    c.drawString(x_pos, current_y, question_text)

                question_idx += len(questions_in_row)
                current_y -= line_height

        # 绘制页脚
        self._draw_footer(c, width)

    def _draw_exam_double_column(self, c: canvas.Canvas, width: float, height: float,
                                 config: ExamConfig, questions: list[Question]):
        """双列排版"""
        header_bottom = self._draw_exam_header(c, width, height, config, compact=False)

        # 将问题分成两列
        mid_x = width / 2
        margin_left = 35
        margin_right = 35
        col_width = (width - margin_left - margin_right) / 2

        current_y_left = header_bottom - 20
        current_y_right = header_bottom - 20
        current_section = None
        line_height = 18

        # 绘制中线
        c.setLineWidth(0.5)
        c.line(mid_x, header_bottom - 10, mid_x, 60)

        question_idx = 0
        use_left_column = True

        while question_idx < len(questions):
            question = questions[question_idx]

            # 选择当前列
            current_y = current_y_left if use_left_column else current_y_right
            x_offset = margin_left if use_left_column else mid_x + margin_left

            # 检查是否需要换页
            if current_y < 80:
                if use_left_column:
                    # 先切换到右列
                    use_left_column = False
                    question_idx -= 1
                    question_idx += 1
                    continue
                else:
                    # 换页
                    c.showPage()
                    header_bottom = self._draw_exam_header(c, width, height, config, compact=False)
                    current_y_left = header_bottom - 20
                    current_y_right = header_bottom - 20
                    use_left_column = True
                    c.setLineWidth(0.5)
                    c.line(mid_x, header_bottom - 10, mid_x, 60)
                    current_section = None
                    continue

            # 绘制题型标题
            if current_section != question.section_title:
                current_section = question.section_title
                c.setFont(self.font_name, 10)
                current_y -= 15
                section_info = f"{current_section} (每题{question.score}分)"
                c.drawString(x_offset, current_y, section_info)
                current_y -= 16
                c.setFont(self.font_name, 9)

            # 绘制题目
            question_text = f"{question.content} = ______"
            # 确保题目不超过列宽
            if c.stringWidth(question_text, self.font_name, 9) > col_width - 20:
                question_text = f"{question.content} = ___"

            c.drawString(x_offset, current_y, question_text)
            current_y -= line_height

            # 更新对应列的y坐标
            if use_left_column:
                current_y_left = current_y
            else:
                current_y_right = current_y

            # 切换列
            use_left_column = not use_left_column
            question_idx += 1

        # 绘制页脚
        self._draw_footer(c, width)

    def _draw_exam_compact(self, c: canvas.Canvas, width: float, height: float,
                          config: ExamConfig, questions: list[Question]):
        """紧凑型排版(最紧凑)"""
        header_bottom = self._draw_exam_header(c, width, height, config, compact=True)
        current_y = header_bottom - 15
        current_section = None
        margin_left = 35
        line_height = 15
        questions_per_row = 3  # 每行3题

        c.setFont(self.font_name, 8)

        question_idx = 0
        while question_idx < len(questions):
            question = questions[question_idx]

            # 检查是否需要换页
            if current_y < 60:
                c.showPage()
                header_bottom = self._draw_exam_header(c, width, height, config, compact=True)
                current_y = header_bottom - 15
                c.setFont(self.font_name, 8)
                current_section = None

            # 绘制题型标题
            if current_section != question.section_title:
                current_section = question.section_title
                c.setFont(self.font_name, 9)
                current_y -= 12
                section_info = f"{current_section} (每题{question.score}分)"
                c.drawString(margin_left, current_y, section_info)
                current_y -= 14
                c.setFont(self.font_name, 8)

            # 三列布局
            questions_in_row = []
            for i in range(questions_per_row):
                if question_idx + i < len(questions):
                    q = questions[question_idx + i]
                    if q.section_title == current_section:
                        questions_in_row.append(q)
                    else:
                        break

            if questions_in_row:
                col_width = (width - 2 * margin_left) / questions_per_row
                for i, q in enumerate(questions_in_row):
                    x_pos = margin_left + i * col_width
                    question_text = f"{q.content}=__"
                    c.drawString(x_pos, current_y, question_text)

                question_idx += len(questions_in_row)
                current_y -= line_height

        # 绘制页脚
        self._draw_footer(c, width)

    def _draw_footer(self, c: canvas.Canvas, width: float):
        """绘制页脚"""
        c.setFont(self.font_name, 8)
        footer_text = "数学练习生成器 - 祝你考试顺利!"
        c.drawCentredString(width / 2, 30, footer_text)

    def _get_grade_name(self, grade: str) -> str:
        """获取年级名称"""
        grade_map = {
            "grade1": "一年级",
            "grade2": "二年级",
            "grade3": "三年级",
            "grade4": "四年级",
            "grade5": "五年级",
            "grade6": "六年级",
        }
        return grade_map.get(grade, grade)


# 创建单例
exam_generator = ExamGenerator()
