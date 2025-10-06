"""
题目相关数据模式
"""
from pydantic import BaseModel, Field
from typing import List, Optional
from enum import Enum

class Grade(str, Enum):
    """年级枚举"""
    grade1 = "grade1"
    grade2 = "grade2"
    grade3 = "grade3"
    grade4 = "grade4"
    grade5 = "grade5"
    grade6 = "grade6"

class OperationType(str, Enum):
    """运算类型枚举"""
    addition = "addition"
    subtraction = "subtraction"
    addition_subtraction = "addition_subtraction"
    multiplication = "multiplication"
    division = "division"
    multiplication_division = "multiplication_division"
    mixed = "mixed"
    continuous_addition = "continuous_addition"
    continuous_subtraction = "continuous_subtraction"
    fill_blank = "fill_blank"

class SpecialPractice(str, Enum):
    """专项练习类型枚举"""
    none = "none"  # 无专项练习

    # === 一年级专项练习 ===
    # 5以内
    within5_addition = "within5_addition"  # 5以内加法
    within5_subtraction = "within5_subtraction"  # 5以内减法
    within5_mixed = "within5_mixed"  # 5以内加减法

    # 10以内
    within10_addition = "within10_addition"  # 10以内加法
    within10_subtraction = "within10_subtraction"  # 10以内减法
    within10_mixed = "within10_mixed"  # 10以内加减法
    within10_fill_blank = "within10_fill_blank"  # 10以内填括号

    # 凑10
    make_ten = "make_ten"  # 凑10练习

    # 20以内进退位
    carry_addition_20 = "carry_addition_20"  # 20以内进位加法
    borrow_subtraction_20 = "borrow_subtraction_20"  # 20以内退位减法

    # 20以内不进退位
    within20_no_carry_addition = "within20_no_carry_addition"  # 20以内不进位加法
    within20_no_borrow_subtraction = "within20_no_borrow_subtraction"  # 20以内不退位减法

    # 20以内加减法
    within20_addition = "within20_addition"  # 20以内的加法
    within20_subtraction = "within20_subtraction"  # 20以内的减法
    within20_mixed = "within20_mixed"  # 20以内的加减法
    within20_fill_blank = "within20_fill_blank"  # 20以内填括号

    # 整十数运算
    tens_plus_ones = "tens_plus_ones"  # 整十数加一位数
    tens_minus_ones = "tens_minus_ones"  # 整十数减一位数
    tens_plus_tens = "tens_plus_tens"  # 整十数加整十数
    tens_minus_tens = "tens_minus_tens"  # 整十数减整十数

    # 两位数运算
    two_digit_plus_one = "two_digit_plus_one"  # 两位数加一位数
    two_digit_minus_one = "two_digit_minus_one"  # 两位数减一位数
    two_digit_plus_tens = "two_digit_plus_tens"  # 两位数加整十数
    two_digit_minus_tens = "two_digit_minus_tens"  # 两位数减整十数

    # 综合练习
    semester1_comprehensive = "semester1_comprehensive"  # 第一册数学计算综合练习题
    semester2_comprehensive = "semester2_comprehensive"  # 第二册数学计算综合练习题
    within100_fill_blank = "within100_fill_blank"  # 100以内的填括号

    # 10以内连加连减
    within10_continuous_add = "within10_continuous_add"  # 10以内三个数连加
    within10_continuous_subtract = "within10_continuous_subtract"  # 10以内三个数连减
    within10_continuous_mixed = "within10_continuous_mixed"  # 10以内三个数连加连减混合
    within10_add_sub_mixed = "within10_add_sub_mixed"  # 10以内的加减混合

    # 20以内连加连减
    within20_continuous_add = "within20_continuous_add"  # 20以内三个数的加法
    within20_continuous_subtract = "within20_continuous_subtract"  # 20以内三个数的减法
    within20_continuous_mixed = "within20_continuous_mixed"  # 20以内三个数的加减法
    within20_add_sub_mixed = "within20_add_sub_mixed"  # 20以内的加减混合

    # 100以内连加连减
    within100_continuous_add = "within100_continuous_add"  # 和在100以内的连加
    within100_continuous_subtract = "within100_continuous_subtract"  # 被减数在100以内的连减
    within100_continuous_mixed = "within100_continuous_mixed"  # 100以内连加连减混合运算

    # 单位换算
    yuan_jiao_fen = "yuan_jiao_fen"  # 元、角、分的单位换算

    # 其他
    compare = "compare"  # 比大小
    continuous_add = "continuous_add"  # 连加(3个数)
    continuous_subtract = "continuous_subtract"  # 连减(3个数)

    # 保留旧的枚举值以兼容
    fill_blank = "fill_blank"  # 填括号(通用)
    carry_addition = "carry_addition"  # 进位加法(通用)
    borrow_subtraction = "borrow_subtraction"  # 退位减法(通用)

    # === 二年级专项练习 ===
    # 两位数加减法
    two_digit_add_two_digit = "two_digit_add_two_digit"  # 两位数加两位数的加法（和在一百以内的）
    two_digit_sub_two_digit = "two_digit_sub_two_digit"  # 两位数减两位数的减法
    tens_sub_two_digit = "tens_sub_two_digit"  # 整十数减两位数的减法
    two_digit_mixed = "two_digit_mixed"  # 两位数的加减法

    # 乘法口诀
    multiplication_within6 = "multiplication_within6"  # 6以内的乘法口诀
    multiplication_within9 = "multiplication_within9"  # 9以内的乘法口诀

    # 表内除法
    division_within6 = "division_within6"  # 6以内的表内除法
    division_within9 = "division_within9"  # 9以内的表内除法

    # 表内乘除法
    mul_div_within6 = "mul_div_within6"  # 6以内的表内乘除法
    mul_div_within9 = "mul_div_within9"  # 9以内的表内乘除法

    # 整千数运算
    thousands_addition = "thousands_addition"  # 整千数的加法（和在一万以内的）
    thousands_subtraction = "thousands_subtraction"  # 整千数的减法
    thousands_mixed = "thousands_mixed"  # 整千数的加减法

    # 整十数运算(进退位)
    tens_carry_addition = "tens_carry_addition"  # 整十数加整十数的加法（进位的）
    tens_borrow_subtraction = "tens_borrow_subtraction"  # 整十数减整十数的减法（退位的）
    tens_mixed_over100 = "tens_mixed_over100"  # 整十数加减法（和超过一百的,退位的）

    # 整百数运算(进退位)
    hundreds_carry_addition = "hundreds_carry_addition"  # 整百数加整百数的加法（进位的）
    hundreds_borrow_subtraction = "hundreds_borrow_subtraction"  # 整百数减整百数的减法（退位的）
    hundreds_mixed_over1000 = "hundreds_mixed_over1000"  # 整百数加减法（和超过一千的,退位的）

    # 三位数运算(尾数是0)
    three_digit_tail0_addition = "three_digit_tail0_addition"  # 尾数是0三位数加法（和在一千以内的）
    three_digit_tail0_subtraction = "three_digit_tail0_subtraction"  # 尾数是0三位数减法（退位的）
    three_digit_tail0_mixed = "three_digit_tail0_mixed"  # 尾数是0三位数加减法

    # 混合运算
    mul_add_mixed = "mul_add_mixed"  # 表内乘加混合
    same_number_continuous_add = "same_number_continuous_add"  # 10以内相同整数连加
    div_add_mixed = "div_add_mixed"  # 10以内除法加法混合运算
    continuous_multiplication = "continuous_multiplication"  # 10以内整数连乘
    continuous_division = "continuous_division"  # 10以内整数连除
    mul_div_mixed_within10 = "mul_div_mixed_within10"  # 10以内整数乘除混合运算

    # 单位换算和比较
    length_unit_conversion = "length_unit_conversion"  # 长度单位认识（米,厘米）
    time_unit_conversion = "time_unit_conversion"  # 时间单位换算
    time_comparison = "time_comparison"  # 时间大小比较

    # 有余数除法
    division_with_remainder = "division_with_remainder"  # 有余数的除法

    # 含括号混合运算
    bracket_mixed_operation = "bracket_mixed_operation"  # 含有小括号的混合运算

    # === 三年级专项练习 ===
    # 两位数和三位数加减法
    two_digit_add_over100 = "two_digit_add_over100"  # 两位数加两位数(含和超过一百的)
    three_digit_add_three_digit = "three_digit_add_three_digit"  # 三位数加三位数(含连续进位)
    three_digit_sub_three_digit = "three_digit_sub_three_digit"  # 三位数减三位数(含连续退位)
    hundreds_sub_three_digit = "hundreds_sub_three_digit"  # 整百数减三位数
    three_digit_mixed = "three_digit_mixed"  # 三位数的加减法

    # 一位数乘法
    one_digit_mul_tens = "one_digit_mul_tens"  # 一位数乘整十数
    one_digit_mul_two_digit = "one_digit_mul_two_digit"  # 一位数乘两位数
    one_digit_mul_three_digit = "one_digit_mul_three_digit"  # 一位数乘三位数
    three_digit_tail0_mul = "three_digit_tail0_mul"  # 尾数是0的三位数乘法

    # 一位数除法
    one_digit_div_tens_hundreds = "one_digit_div_tens_hundreds"  # 一位数除整十整百数
    one_digit_div_two_digit = "one_digit_div_two_digit"  # 一位数除两位数
    one_digit_div_three_digit = "one_digit_div_three_digit"  # 一位数除三位数
    one_digit_div_with_remainder = "one_digit_div_with_remainder"  # 有余数的除数是一位数除法
    one_digit_div_decimal = "one_digit_div_decimal"  # 余数有一位小数的除法

    # 多位数乘法
    tens_mul_tens = "tens_mul_tens"  # 整十数乘整十数
    hundreds_mul_tens = "hundreds_mul_tens"  # 整百数乘整十数
    tens_mul_two_digit = "tens_mul_two_digit"  # 整十数乘两位数
    two_digit_mul_two_digit = "two_digit_mul_two_digit"  # 两位数乘两位数

    # 几何计算
    rectangle_square_perimeter = "rectangle_square_perimeter"  # 长方形、正方形周长计算
    perimeter_to_side = "perimeter_to_side"  # 根据周长求长方形长或宽、正方形边长
    rectangle_square_area = "rectangle_square_area"  # 长方形、正方形面积计算
    area_to_side = "area_to_side"  # 根据面积求长方形长或宽、正方形边长

    # 大数运算和混合运算
    within_10000_add_sub = "within_10000_add_sub"  # 万以内的加减法
    one_digit_four_operations = "one_digit_four_operations"  # 一位数的四则运算
    one_digit_mul_hundreds = "one_digit_mul_hundreds"  # 一位数乘整百数
    three_digit_with_0_mul_one = "three_digit_with_0_mul_one"  # 中间有0的三位数乘以一位数
    three_digit_tail0_mul_one = "three_digit_tail0_mul_one"  # 末尾是0的三位数乘一位数
    two_digit_continuous_mul_one = "two_digit_continuous_mul_one"  # 两位数连续乘一位数

    # 除法专项
    two_digit_div_one_exact = "two_digit_div_one_exact"  # 两位数除以一位数(首位能整除)
    two_digit_div_one_remainder = "two_digit_div_one_remainder"  # 两位数除以一位数(有余数)
    hundreds_continuous_div = "hundreds_continuous_div"  # 整百数连续除以一位数
    three_digit_div_with_0 = "three_digit_div_with_0"  # 一位数除三位数(商中间有0)

    # 其他
    two_digit_continuous_sub = "two_digit_continuous_sub"  # 百以内两位数连减两位数
    within_1000_compare = "within_1000_compare"  # 千以内的数字比较
    weight_unit_conversion = "weight_unit_conversion"  # 重量单位的换算
    time_calculation = "time_calculation"  # 简单时间的换算
    operations_compare = "operations_compare"  # 百以内的加减乘除法大小比较

    # === 四年级专项练习 ===
    # 小数加减法
    decimal_add_sub_1 = "decimal_add_sub_1"  # 小数的加法和减法(一) 例:4.31+7.08
    decimal_add_sub_2 = "decimal_add_sub_2"  # 小数的加法和减法(二) 例:70.06+44.94
    decimal_rounding = "decimal_rounding"  # 小数的保留 例:21.374(保留二位小数)

    # 乘法
    two_digit_mul_one = "two_digit_mul_one"  # 两位数乘一位数 例:71×8
    hundreds_tens_mul_one = "hundreds_tens_mul_one"  # 几百几十数乘一位数 例:600×2
    two_digit_mul_three_digit = "two_digit_mul_three_digit"  # 两位数乘三位数 例:26×351

    # 除法
    tens_div_tens = "tens_div_tens"  # 整十数除整十数 例:80÷40
    three_digit_div_tens = "three_digit_div_tens"  # 三位数除整十数 例:560÷80
    three_digit_div_two_digit_g4 = "three_digit_div_two_digit_g4"  # 三位数除两位数 例:948÷12
    three_digit_div_two_digit_g4_2 = "three_digit_div_two_digit_g4_2"  # 三位数除两位数 例:810÷30
    tens_div_hundreds_tens = "tens_div_hundreds_tens"  # 整十数除几百几十数 例:810÷10

    # 四则运算
    two_digit_four_operations = "two_digit_four_operations"  # 两位数的四则运算 例:24×19-34
    within_1000_four_operations = "within_1000_four_operations"  # 千以内的四则运算 例:826-196÷7
    within_1000_bracket_operations = "within_1000_bracket_operations"  # 千以内含括号的四则运算 例:8×(910-869)

    # 巧算
    within_1000_round_add = "within_1000_round_add"  # 千以内的凑整加法巧算 例:291+144+209
    add_commutative_associative_1 = "add_commutative_associative_1"  # 应用加法交换律和结合律简便计算1 例:184+316+178
    add_commutative_associative_2 = "add_commutative_associative_2"  # 应用加法交换律和结合律简便计算2 例:166+(188+234)
    operation_laws = "operation_laws"  # 运用运算律巧算的算法 例:19×25×2
    mul_distributive_1 = "mul_distributive_1"  # 巧用乘法分配律(一) 例:77×74-27×74
    mul_distributive_2 = "mul_distributive_2"  # 巧用乘法分配律(二) 例:579÷7-159÷7

    # 近似数和比较
    approximate_wan_yi = "approximate_wan_yi"  # 以万和亿做单位的近似数认识 例:129000≈?万
    compare_within_1000_expressions = "compare_within_1000_expressions"  # 比较千以内的算式大小比较 例:71×85+211 ○ 71×(85+211)

    # === 五年级专项练习 ===
    # 小数运算
    decimal_mul_within10 = "decimal_mul_within10"  # 10以内小数乘法 例:8.3×2.9
    decimal_mul_tens_hundreds = "decimal_mul_tens_hundreds"  # 10以内小数乘整十整百数 例:6.8×20 或 0.2×500
    decimal_mul_div_mixed = "decimal_mul_div_mixed"  # 10以内小数乘法除法混运算 例:7.46×9.83 或 1.46÷0.2
    decimal_mul_integer = "decimal_mul_integer"  # 10以内小数乘整数 例:7.46×8
    decimal_add_sub_mul_mixed = "decimal_add_sub_mul_mixed"  # 10以内小数加减乘混运算 例:7.7-6.7×0.7

    # 小数除法(保留位数)
    decimal_div_round_int = "decimal_div_round_int"  # 10以内小数除法,商保留整数 例:1.09÷0.2≈?
    decimal_div_round_1 = "decimal_div_round_1"  # 20以内小数除法,商保留一位小数 例:9.09÷0.2≈?
    decimal_div_round_2 = "decimal_div_round_2"  # 20以内小数除法,商保留两位小数 例:14.15÷0.4≈?
    decimal_div_round_int_20 = "decimal_div_round_int_20"  # 20以内小数除法,商保留整数 例:17.31÷0.4≈?

    # 平行四边形面积
    parallelogram_area = "parallelogram_area"  # 平行四边形面积计算 例:边长17cm,高63cm
    parallelogram_height = "parallelogram_height"  # 已知边长和面积求高 例:边长91cm,面积5642cm²
    parallelogram_side = "parallelogram_side"  # 已知面积和高求边长 例:面积1170cm²,高18cm

    # 三角形面积
    triangle_area = "triangle_area"  # 三角形面积计算 例:底39cm,高42cm
    triangle_height = "triangle_height"  # 已知面积和底求高 例:底34cm,面积663cm²
    triangle_base = "triangle_base"  # 已知面积和高求底 例:面积198cm²,高33cm

    # 梯形面积
    trapezoid_area = "trapezoid_area"  # 梯形面积计算 例:上底31cm,下底38cm,高23cm
    trapezoid_height = "trapezoid_height"  # 已知上下底之和和面积求高 例:上下底之和22cm,面积121cm²
    trapezoid_bases_sum = "trapezoid_bases_sum"  # 已知高和面积求上下底之和 例:高20cm,面积460cm²

    # π相关
    pi_mul_one_digit = "pi_mul_one_digit"  # π乘一位整数 例:3.14×5
    pi_mul_two_digit = "pi_mul_two_digit"  # π乘两位整数 例:3.14×92

    # === 六年级专项练习 ===
    # 百分数与小数互转
    decimal_to_percent = "decimal_to_percent"  # 小数转换百分数 例:0.44=?%
    percent_to_decimal = "percent_to_decimal"  # 百分数转换小数 例:92%=?

    # 圆的计算
    circle_perimeter = "circle_perimeter"  # 圆的周长(π=3.14) 例:半径9,周长=?
    circle_area = "circle_area"  # 圆的面积(π=3.14) 例:半径9,面积=?

    # 立体图形体积
    cylinder_volume = "cylinder_volume"  # 圆柱的体积 例:底面积13,高2,体积=?
    cone_volume = "cone_volume"  # 圆锥的体积 例:底面积9,高9,体积=?

class NumberRange(str, Enum):
    """数值范围枚举"""
    within5 = "within5"
    within10 = "within10"
    within20 = "within20"
    within50 = "within50"
    within100 = "within100"
    within1000 = "within1000"

class QuestionFormat(str, Enum):
    """题目格式枚举"""
    horizontal = "horizontal"  # 横式: 3 + 5 =
    vertical = "vertical"      # 竖式
    fill_blank = "fill_blank"  # 填空: ( ) + 5 = 10

class Layout(str, Enum):
    """页面布局枚举"""
    standard = "standard"
    compact = "compact"
    large_font = "large_font"

class QuestionConfig(BaseModel):
    """题目配置"""
    grade: Grade
    operation_type: OperationType
    number_range: NumberRange
    total_questions: int = Field(ge=1, le=200, description="题目数量")
    layout: Layout = Layout.standard
    question_format: QuestionFormat = QuestionFormat.horizontal
    special_practice: SpecialPractice = SpecialPractice.none  # 专项练习类型

class Question(BaseModel):
    """题目"""
    index: int
    content: str
    answer: str
    difficulty: str = "medium"  # easy, medium, hard
    operation_type: str
    section_title: Optional[str] = None  # 所属题型标题(用于试卷)
    score: Optional[int] = None  # 题目分数(用于试卷)

class QuestionGenerateResponse(BaseModel):
    """生成题目响应"""
    questions: List[Question]
    config: QuestionConfig
    generated_at: str

class ApiResponse(BaseModel):
    """API统一响应格式"""
    code: int = 200
    message: str = "success"
    data: Optional[dict] = None