"""
试卷模板配置
每个年级预定义多个试卷模板,题型使用专项练习
"""
from typing import List, Dict

# 试卷模板结构
# {
#     "id": "模板ID",
#     "name": "模板名称",
#     "grade": "年级",
#     "total_score": 总分,
#     "duration": 时长(分钟),
#     "sections": [
#         {
#             "title": "题型标题",
#             "total_questions": 题目数量,
#             "score_per_question": 每题分数,
#             "special_practice": "专项练习类型"
#         }
#     ]
# }

# 一年级试卷模板
GRADE1_TEMPLATES = [
    {
        "id": "grade1_basic",
        "name": "一年级基础练习",
        "grade": "grade1",
        "total_score": 100,
        "duration": 60,
        "sections": [
            {
                "title": "一、10以内加法",
                "total_questions": 20,
                "score_per_question": 2,
                "special_practice": "within10_addition"
            },
            {
                "title": "二、10以内减法",
                "total_questions": 20,
                "score_per_question": 2,
                "special_practice": "within10_subtraction"
            },
            {
                "title": "三、凑10练习",
                "total_questions": 10,
                "score_per_question": 3,
                "special_practice": "make_ten"
            },
        ]
    },
    {
        "id": "grade1_advanced",
        "name": "一年级进阶练习",
        "grade": "grade1",
        "total_score": 100,
        "duration": 60,
        "sections": [
            {
                "title": "一、20以内进位加法",
                "total_questions": 15,
                "score_per_question": 3,
                "special_practice": "carry_addition_20"
            },
            {
                "title": "二、20以内退位减法",
                "total_questions": 15,
                "score_per_question": 3,
                "special_practice": "borrow_subtraction_20"
            },
            {
                "title": "三、20以内加减混合",
                "total_questions": 10,
                "score_per_question": 2.5,
                "special_practice": "within20_mixed"
            },
        ]
    },
    {
        "id": "grade1_comprehensive",
        "name": "一年级综合测试",
        "grade": "grade1",
        "total_score": 100,
        "duration": 90,
        "sections": [
            {
                "title": "一、10以内加减法",
                "total_questions": 20,
                "score_per_question": 1.5,
                "special_practice": "within10_mixed"
            },
            {
                "title": "二、20以内加法",
                "total_questions": 15,
                "score_per_question": 2,
                "special_practice": "within20_addition"
            },
            {
                "title": "三、20以内减法",
                "total_questions": 15,
                "score_per_question": 2,
                "special_practice": "within20_subtraction"
            },
            {
                "title": "四、填括号",
                "total_questions": 10,
                "score_per_question": 2,
                "special_practice": "within20_fill_blank"
            },
        ]
    },
]

# 二年级试卷模板
GRADE2_TEMPLATES = [
    {
        "id": "grade2_basic",
        "name": "二年级基础练习",
        "grade": "grade2",
        "total_score": 100,
        "duration": 60,
        "sections": [
            {
                "title": "一、表内乘法",
                "total_questions": 20,
                "score_per_question": 2,
                "special_practice": "multiplication_within9"
            },
            {
                "title": "二、表内除法",
                "total_questions": 20,
                "score_per_question": 2,
                "special_practice": "division_within9"
            },
            {
                "title": "三、100以内加减法",
                "total_questions": 10,
                "score_per_question": 3,
                "special_practice": "two_digit_mixed"
            },
        ]
    },
    {
        "id": "grade2_comprehensive",
        "name": "二年级综合测试",
        "grade": "grade2",
        "total_score": 100,
        "duration": 90,
        "sections": [
            {
                "title": "一、两位数加两位数",
                "total_questions": 15,
                "score_per_question": 2,
                "special_practice": "two_digit_add_two_digit"
            },
            {
                "title": "二、两位数减两位数",
                "total_questions": 15,
                "score_per_question": 2,
                "special_practice": "two_digit_sub_two_digit"
            },
            {
                "title": "三、表内乘除法混合",
                "total_questions": 15,
                "score_per_question": 3,
                "special_practice": "mul_div_within9"
            },
            {
                "title": "四、填括号",
                "total_questions": 10,
                "score_per_question": 2.5,
                "special_practice": "fill_blank"
            },
        ]
    },
]

# 三年级试卷模板
GRADE3_TEMPLATES = [
    {
        "id": "grade3_basic",
        "name": "三年级基础练习",
        "grade": "grade3",
        "total_score": 100,
        "duration": 60,
        "sections": [
            {
                "title": "一、两位数乘一位数",
                "total_questions": 20,
                "score_per_question": 2,
                "special_practice": "two_digit_mul_one"
            },
            {
                "title": "二、两位数除以一位数",
                "total_questions": 20,
                "score_per_question": 2,
                "special_practice": "two_digit_div_one_exact"
            },
            {
                "title": "三、1000以内加减法",
                "total_questions": 10,
                "score_per_question": 3,
                "special_practice": "within_1000_four_operations"
            },
        ]
    },
    {
        "id": "grade3_comprehensive",
        "name": "三年级综合测试",
        "grade": "grade3",
        "total_score": 100,
        "duration": 90,
        "sections": [
            {
                "title": "一、三位数加三位数",
                "total_questions": 10,
                "score_per_question": 2.5,
                "special_practice": "three_digit_add_three_digit"
            },
            {
                "title": "二、三位数减三位数",
                "total_questions": 10,
                "score_per_question": 2.5,
                "special_practice": "three_digit_sub_three_digit"
            },
            {
                "title": "三、一位数乘两位数",
                "total_questions": 12,
                "score_per_question": 3,
                "special_practice": "one_digit_mul_two_digit"
            },
            {
                "title": "四、有余数的除法",
                "total_questions": 10,
                "score_per_question": 3,
                "special_practice": "division_with_remainder"
            },
            {
                "title": "五、长度单位换算",
                "total_questions": 8,
                "score_per_question": 2.5,
                "special_practice": "length_unit_conversion"
            },
        ]
    },
]

# 四年级试卷模板
GRADE4_TEMPLATES = [
    {
        "id": "grade4_basic",
        "name": "四年级基础练习",
        "grade": "grade4",
        "total_score": 100,
        "duration": 60,
        "sections": [
            {
                "title": "一、两位数乘两位数",
                "total_questions": 15,
                "score_per_question": 3,
                "special_practice": "two_digit_mul_two_digit"
            },
            {
                "title": "二、三位数除以两位数",
                "total_questions": 15,
                "score_per_question": 3,
                "special_practice": "three_digit_div_two_digit_g4"
            },
            {
                "title": "三、运算定律应用",
                "total_questions": 10,
                "score_per_question": 2.5,
                "special_practice": "operation_laws"
            },
        ]
    },
    {
        "id": "grade4_comprehensive",
        "name": "四年级综合测试",
        "grade": "grade4",
        "total_score": 100,
        "duration": 90,
        "sections": [
            {
                "title": "一、小数加减法(一位小数)",
                "total_questions": 12,
                "score_per_question": 2.5,
                "special_practice": "decimal_add_sub_1"
            },
            {
                "title": "二、两位数乘两位数",
                "total_questions": 10,
                "score_per_question": 3,
                "special_practice": "two_digit_mul_two_digit"
            },
            {
                "title": "三、三位数除以两位数",
                "total_questions": 10,
                "score_per_question": 3.5,
                "special_practice": "three_digit_div_two_digit_g4_2"
            },
            {
                "title": "四、长方形正方形周长",
                "total_questions": 6,
                "score_per_question": 3,
                "special_practice": "rectangle_square_perimeter"
            },
            {
                "title": "五、长方形正方形面积",
                "total_questions": 6,
                "score_per_question": 3,
                "special_practice": "rectangle_square_area"
            },
        ]
    },
]

# 五年级试卷模板
GRADE5_TEMPLATES = [
    {
        "id": "grade5_basic",
        "name": "五年级基础练习",
        "grade": "grade5",
        "total_score": 100,
        "duration": 60,
        "sections": [
            {
                "title": "一、小数乘法",
                "total_questions": 15,
                "score_per_question": 3,
                "special_practice": "decimal_mul_integer"
            },
            {
                "title": "二、小数除法",
                "total_questions": 15,
                "score_per_question": 3,
                "special_practice": "decimal_div_round_1"
            },
            {
                "title": "三、小数四则混合运算",
                "total_questions": 10,
                "score_per_question": 2.5,
                "special_practice": "decimal_add_sub_mul_mixed"
            },
        ]
    },
    {
        "id": "grade5_comprehensive",
        "name": "五年级综合测试",
        "grade": "grade5",
        "total_score": 100,
        "duration": 90,
        "sections": [
            {
                "title": "一、小数乘整数",
                "total_questions": 10,
                "score_per_question": 2.5,
                "special_practice": "decimal_mul_integer"
            },
            {
                "title": "二、小数除以整数(保留一位小数)",
                "total_questions": 10,
                "score_per_question": 3,
                "special_practice": "decimal_div_round_1"
            },
            {
                "title": "三、平行四边形面积",
                "total_questions": 8,
                "score_per_question": 3,
                "special_practice": "parallelogram_area"
            },
            {
                "title": "四、三角形面积",
                "total_questions": 8,
                "score_per_question": 3,
                "special_practice": "triangle_area"
            },
            {
                "title": "五、梯形面积",
                "total_questions": 8,
                "score_per_question": 3.5,
                "special_practice": "trapezoid_area"
            },
        ]
    },
]

# 六年级试卷模板
GRADE6_TEMPLATES = [
    {
        "id": "grade6_basic",
        "name": "六年级基础练习",
        "grade": "grade6",
        "total_score": 100,
        "duration": 60,
        "sections": [
            {
                "title": "一、分数乘法",
                "total_questions": 20,
                "score_per_question": 2,
                "special_practice": "pi_mul_one_digit"
            },
            {
                "title": "二、分数除法",
                "total_questions": 20,
                "score_per_question": 2,
                "special_practice": "pi_mul_two_digit"
            },
            {
                "title": "三、百分数",
                "total_questions": 10,
                "score_per_question": 3,
                "special_practice": "decimal_to_percent"
            },
        ]
    },
    {
        "id": "grade6_comprehensive",
        "name": "六年级综合测试",
        "grade": "grade6",
        "total_score": 100,
        "duration": 90,
        "sections": [
            {
                "title": "一、小数与百分数互化",
                "total_questions": 10,
                "score_per_question": 2,
                "special_practice": "decimal_to_percent"
            },
            {
                "title": "二、百分数与小数互化",
                "total_questions": 10,
                "score_per_question": 2,
                "special_practice": "percent_to_decimal"
            },
            {
                "title": "三、圆的周长",
                "total_questions": 8,
                "score_per_question": 3.5,
                "special_practice": "circle_perimeter"
            },
            {
                "title": "四、圆的面积",
                "total_questions": 8,
                "score_per_question": 3.5,
                "special_practice": "circle_area"
            },
            {
                "title": "五、圆柱体积",
                "total_questions": 6,
                "score_per_question": 4,
                "special_practice": "cylinder_volume"
            },
        ]
    },
]

# 所有模板映射
EXAM_TEMPLATES: Dict[str, List[Dict]] = {
    "grade1": GRADE1_TEMPLATES,
    "grade2": GRADE2_TEMPLATES,
    "grade3": GRADE3_TEMPLATES,
    "grade4": GRADE4_TEMPLATES,
    "grade5": GRADE5_TEMPLATES,
    "grade6": GRADE6_TEMPLATES,
}


def get_templates_by_grade(grade: str) -> List[Dict]:
    """获取指定年级的所有模板"""
    return EXAM_TEMPLATES.get(grade, [])


def get_template_by_id(template_id: str) -> Dict | None:
    """根据模板ID获取模板"""
    for templates in EXAM_TEMPLATES.values():
        for template in templates:
            if template["id"] == template_id:
                return template
    return None
