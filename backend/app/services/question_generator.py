"""
题目生成服务
"""
import random
from typing import List, Set, Tuple
from app.schemas.question import (
    Question, QuestionConfig, OperationType, NumberRange, QuestionFormat, SpecialPractice
)

class QuestionGenerator:
    """题目生成器"""

    # 数值范围映射
    RANGE_MAP = {
        NumberRange.within5: 5,
        NumberRange.within10: 10,
        NumberRange.within20: 20,
        NumberRange.within50: 50,
        NumberRange.within100: 100,
        NumberRange.within1000: 1000
    }

    def generate(self, config: QuestionConfig) -> List[Question]:
        """
        生成题目

        Args:
            config: 题目配置

        Returns:
            题目列表
        """
        questions = []
        used_questions: Set[str] = set()  # 用于去重

        for i in range(config.total_questions):
            # 生成单个题目
            question = self._generate_single(config, used_questions)
            question.index = i + 1
            questions.append(question)

        return questions

    def _generate_single(self, config: QuestionConfig, used: Set[str]) -> Question:
        """生成单个题目"""
        max_attempts = 100  # 最大尝试次数，避免死循环

        for _ in range(max_attempts):
            # 优先检查专项练习
            if config.special_practice != SpecialPractice.none:
                # 一年级专项练习
                # 5以内
                if config.special_practice == SpecialPractice.within5_addition:
                    question = self._generate_within5_addition(config)
                elif config.special_practice == SpecialPractice.within5_subtraction:
                    question = self._generate_within5_subtraction(config)
                elif config.special_practice == SpecialPractice.within5_mixed:
                    question = self._generate_within5_mixed(config)
                # 10以内
                elif config.special_practice == SpecialPractice.within10_addition:
                    question = self._generate_within10_addition(config)
                elif config.special_practice == SpecialPractice.within10_subtraction:
                    question = self._generate_within10_subtraction(config)
                elif config.special_practice == SpecialPractice.within10_mixed:
                    question = self._generate_within10_mixed(config)
                elif config.special_practice == SpecialPractice.within10_fill_blank:
                    question = self._generate_within10_fill_blank(config)
                elif config.special_practice == SpecialPractice.make_ten:
                    question = self._generate_make_ten(config)
                # 20以内
                elif config.special_practice == SpecialPractice.carry_addition_20:
                    question = self._generate_carry_addition_20(config)
                elif config.special_practice == SpecialPractice.borrow_subtraction_20:
                    question = self._generate_borrow_subtraction_20(config)
                elif config.special_practice == SpecialPractice.within20_no_carry_addition:
                    question = self._generate_within20_no_carry_addition(config)
                elif config.special_practice == SpecialPractice.within20_no_borrow_subtraction:
                    question = self._generate_within20_no_borrow_subtraction(config)
                elif config.special_practice == SpecialPractice.within20_addition:
                    question = self._generate_within20_addition(config)
                elif config.special_practice == SpecialPractice.within20_subtraction:
                    question = self._generate_within20_subtraction(config)
                elif config.special_practice == SpecialPractice.within20_mixed:
                    question = self._generate_within20_mixed(config)
                elif config.special_practice == SpecialPractice.within20_fill_blank:
                    question = self._generate_within20_fill_blank(config)
                # 整十数运算
                elif config.special_practice == SpecialPractice.tens_plus_ones:
                    question = self._generate_tens_plus_ones(config)
                elif config.special_practice == SpecialPractice.tens_minus_ones:
                    question = self._generate_tens_minus_ones(config)
                elif config.special_practice == SpecialPractice.tens_plus_tens:
                    question = self._generate_tens_plus_tens(config)
                elif config.special_practice == SpecialPractice.tens_minus_tens:
                    question = self._generate_tens_minus_tens(config)
                # 两位数运算
                elif config.special_practice == SpecialPractice.two_digit_plus_one:
                    question = self._generate_two_digit_plus_one(config)
                elif config.special_practice == SpecialPractice.two_digit_minus_one:
                    question = self._generate_two_digit_minus_one(config)
                elif config.special_practice == SpecialPractice.two_digit_plus_tens:
                    question = self._generate_two_digit_plus_tens(config)
                elif config.special_practice == SpecialPractice.two_digit_minus_tens:
                    question = self._generate_two_digit_minus_tens(config)
                # 综合练习
                elif config.special_practice == SpecialPractice.semester1_comprehensive:
                    question = self._generate_semester1_comprehensive(config)
                elif config.special_practice == SpecialPractice.semester2_comprehensive:
                    question = self._generate_semester2_comprehensive(config)
                elif config.special_practice == SpecialPractice.within100_fill_blank:
                    question = self._generate_within100_fill_blank(config)
                # 10以内连加连减
                elif config.special_practice == SpecialPractice.within10_continuous_add:
                    question = self._generate_within10_continuous_add(config)
                elif config.special_practice == SpecialPractice.within10_continuous_subtract:
                    question = self._generate_within10_continuous_subtract(config)
                elif config.special_practice == SpecialPractice.within10_continuous_mixed:
                    question = self._generate_within10_continuous_mixed(config)
                elif config.special_practice == SpecialPractice.within10_add_sub_mixed:
                    question = self._generate_within10_add_sub_mixed(config)
                # 20以内连加连减
                elif config.special_practice == SpecialPractice.within20_continuous_add:
                    question = self._generate_within20_continuous_add(config)
                elif config.special_practice == SpecialPractice.within20_continuous_subtract:
                    question = self._generate_within20_continuous_subtract(config)
                elif config.special_practice == SpecialPractice.within20_continuous_mixed:
                    question = self._generate_within20_continuous_mixed(config)
                elif config.special_practice == SpecialPractice.within20_add_sub_mixed:
                    question = self._generate_within20_add_sub_mixed(config)
                # 100以内连加连减
                elif config.special_practice == SpecialPractice.within100_continuous_add:
                    question = self._generate_within100_continuous_add(config)
                elif config.special_practice == SpecialPractice.within100_continuous_subtract:
                    question = self._generate_within100_continuous_subtract(config)
                elif config.special_practice == SpecialPractice.within100_continuous_mixed:
                    question = self._generate_within100_continuous_mixed(config)
                # 单位换算
                elif config.special_practice == SpecialPractice.yuan_jiao_fen:
                    question = self._generate_yuan_jiao_fen(config)
                # 其他
                elif config.special_practice == SpecialPractice.compare:
                    question = self._generate_compare(config)
                elif config.special_practice == SpecialPractice.continuous_add:
                    question = self._generate_continuous_add_special(config)
                elif config.special_practice == SpecialPractice.continuous_subtract:
                    question = self._generate_continuous_subtract_special(config)
                # 兼容旧的枚举值
                elif config.special_practice == SpecialPractice.fill_blank:
                    question = self._generate_fill_blank_special(config)
                elif config.special_practice == SpecialPractice.carry_addition:
                    question = self._generate_carry_addition(config)
                elif config.special_practice == SpecialPractice.borrow_subtraction:
                    question = self._generate_borrow_subtraction(config)
                # 二年级专项练习
                elif config.special_practice == SpecialPractice.two_digit_add_two_digit:
                    question = self._generate_two_digit_add_two_digit(config)
                elif config.special_practice == SpecialPractice.two_digit_sub_two_digit:
                    question = self._generate_two_digit_sub_two_digit(config)
                elif config.special_practice == SpecialPractice.tens_sub_two_digit:
                    question = self._generate_tens_sub_two_digit(config)
                elif config.special_practice == SpecialPractice.two_digit_mixed:
                    question = self._generate_two_digit_mixed(config)
                elif config.special_practice == SpecialPractice.multiplication_within6:
                    question = self._generate_multiplication_within6(config)
                elif config.special_practice == SpecialPractice.multiplication_within9:
                    question = self._generate_multiplication_within9(config)
                elif config.special_practice == SpecialPractice.division_within6:
                    question = self._generate_division_within6(config)
                elif config.special_practice == SpecialPractice.division_within9:
                    question = self._generate_division_within9(config)
                elif config.special_practice == SpecialPractice.mul_div_within6:
                    question = self._generate_mul_div_within6(config)
                elif config.special_practice == SpecialPractice.mul_div_within9:
                    question = self._generate_mul_div_within9(config)
                elif config.special_practice == SpecialPractice.thousands_addition:
                    question = self._generate_thousands_addition(config)
                elif config.special_practice == SpecialPractice.thousands_subtraction:
                    question = self._generate_thousands_subtraction(config)
                elif config.special_practice == SpecialPractice.thousands_mixed:
                    question = self._generate_thousands_mixed(config)
                elif config.special_practice == SpecialPractice.tens_carry_addition:
                    question = self._generate_tens_carry_addition(config)
                elif config.special_practice == SpecialPractice.tens_borrow_subtraction:
                    question = self._generate_tens_borrow_subtraction(config)
                elif config.special_practice == SpecialPractice.tens_mixed_over100:
                    question = self._generate_tens_mixed_over100(config)
                elif config.special_practice == SpecialPractice.hundreds_carry_addition:
                    question = self._generate_hundreds_carry_addition(config)
                elif config.special_practice == SpecialPractice.hundreds_borrow_subtraction:
                    question = self._generate_hundreds_borrow_subtraction(config)
                elif config.special_practice == SpecialPractice.hundreds_mixed_over1000:
                    question = self._generate_hundreds_mixed_over1000(config)
                elif config.special_practice == SpecialPractice.three_digit_tail0_addition:
                    question = self._generate_three_digit_tail0_addition(config)
                elif config.special_practice == SpecialPractice.three_digit_tail0_subtraction:
                    question = self._generate_three_digit_tail0_subtraction(config)
                elif config.special_practice == SpecialPractice.three_digit_tail0_mixed:
                    question = self._generate_three_digit_tail0_mixed(config)
                elif config.special_practice == SpecialPractice.mul_add_mixed:
                    question = self._generate_mul_add_mixed(config)
                elif config.special_practice == SpecialPractice.same_number_continuous_add:
                    question = self._generate_same_number_continuous_add(config)
                elif config.special_practice == SpecialPractice.div_add_mixed:
                    question = self._generate_div_add_mixed(config)
                elif config.special_practice == SpecialPractice.continuous_multiplication:
                    question = self._generate_continuous_multiplication(config)
                elif config.special_practice == SpecialPractice.continuous_division:
                    question = self._generate_continuous_division(config)
                elif config.special_practice == SpecialPractice.mul_div_mixed_within10:
                    question = self._generate_mul_div_mixed_within10(config)
                elif config.special_practice == SpecialPractice.length_unit_conversion:
                    question = self._generate_length_unit_conversion(config)
                elif config.special_practice == SpecialPractice.time_unit_conversion:
                    question = self._generate_time_unit_conversion(config)
                elif config.special_practice == SpecialPractice.time_comparison:
                    question = self._generate_time_comparison(config)
                elif config.special_practice == SpecialPractice.division_with_remainder:
                    question = self._generate_division_with_remainder(config)
                elif config.special_practice == SpecialPractice.bracket_mixed_operation:
                    question = self._generate_bracket_mixed_operation(config)
                # 三年级专项练习
                elif config.special_practice == SpecialPractice.two_digit_add_over100:
                    question = self._generate_two_digit_add_over100(config)
                elif config.special_practice == SpecialPractice.three_digit_add_three_digit:
                    question = self._generate_three_digit_add_three_digit(config)
                elif config.special_practice == SpecialPractice.three_digit_sub_three_digit:
                    question = self._generate_three_digit_sub_three_digit(config)
                elif config.special_practice == SpecialPractice.hundreds_sub_three_digit:
                    question = self._generate_hundreds_sub_three_digit(config)
                elif config.special_practice == SpecialPractice.three_digit_mixed:
                    question = self._generate_three_digit_mixed(config)
                elif config.special_practice == SpecialPractice.one_digit_mul_tens:
                    question = self._generate_one_digit_mul_tens(config)
                elif config.special_practice == SpecialPractice.one_digit_mul_two_digit:
                    question = self._generate_one_digit_mul_two_digit(config)
                elif config.special_practice == SpecialPractice.one_digit_mul_three_digit:
                    question = self._generate_one_digit_mul_three_digit(config)
                elif config.special_practice == SpecialPractice.three_digit_tail0_mul:
                    question = self._generate_three_digit_tail0_mul(config)
                elif config.special_practice == SpecialPractice.one_digit_div_tens_hundreds:
                    question = self._generate_one_digit_div_tens_hundreds(config)
                elif config.special_practice == SpecialPractice.one_digit_div_two_digit:
                    question = self._generate_one_digit_div_two_digit(config)
                elif config.special_practice == SpecialPractice.one_digit_div_three_digit:
                    question = self._generate_one_digit_div_three_digit(config)
                elif config.special_practice == SpecialPractice.one_digit_div_with_remainder:
                    question = self._generate_one_digit_div_with_remainder(config)
                elif config.special_practice == SpecialPractice.one_digit_div_decimal:
                    question = self._generate_one_digit_div_decimal(config)
                elif config.special_practice == SpecialPractice.tens_mul_tens:
                    question = self._generate_tens_mul_tens(config)
                elif config.special_practice == SpecialPractice.hundreds_mul_tens:
                    question = self._generate_hundreds_mul_tens(config)
                elif config.special_practice == SpecialPractice.tens_mul_two_digit:
                    question = self._generate_tens_mul_two_digit(config)
                elif config.special_practice == SpecialPractice.two_digit_mul_two_digit:
                    question = self._generate_two_digit_mul_two_digit(config)
                elif config.special_practice == SpecialPractice.rectangle_square_perimeter:
                    question = self._generate_rectangle_square_perimeter(config)
                elif config.special_practice == SpecialPractice.perimeter_to_side:
                    question = self._generate_perimeter_to_side(config)
                elif config.special_practice == SpecialPractice.rectangle_square_area:
                    question = self._generate_rectangle_square_area(config)
                elif config.special_practice == SpecialPractice.area_to_side:
                    question = self._generate_area_to_side(config)
                elif config.special_practice == SpecialPractice.within_10000_add_sub:
                    question = self._generate_within_10000_add_sub(config)
                elif config.special_practice == SpecialPractice.one_digit_four_operations:
                    question = self._generate_one_digit_four_operations(config)
                elif config.special_practice == SpecialPractice.one_digit_mul_hundreds:
                    question = self._generate_one_digit_mul_hundreds(config)
                elif config.special_practice == SpecialPractice.three_digit_with_0_mul_one:
                    question = self._generate_three_digit_with_0_mul_one(config)
                elif config.special_practice == SpecialPractice.three_digit_tail0_mul_one:
                    question = self._generate_three_digit_tail0_mul_one(config)
                elif config.special_practice == SpecialPractice.two_digit_continuous_mul_one:
                    question = self._generate_two_digit_continuous_mul_one(config)
                elif config.special_practice == SpecialPractice.two_digit_div_one_exact:
                    question = self._generate_two_digit_div_one_exact(config)
                elif config.special_practice == SpecialPractice.two_digit_div_one_remainder:
                    question = self._generate_two_digit_div_one_remainder(config)
                elif config.special_practice == SpecialPractice.hundreds_continuous_div:
                    question = self._generate_hundreds_continuous_div(config)
                elif config.special_practice == SpecialPractice.three_digit_div_with_0:
                    question = self._generate_three_digit_div_with_0(config)
                elif config.special_practice == SpecialPractice.two_digit_continuous_sub:
                    question = self._generate_two_digit_continuous_sub(config)
                elif config.special_practice == SpecialPractice.within_1000_compare:
                    question = self._generate_within_1000_compare(config)
                elif config.special_practice == SpecialPractice.weight_unit_conversion:
                    question = self._generate_weight_unit_conversion(config)
                elif config.special_practice == SpecialPractice.time_calculation:
                    question = self._generate_time_calculation(config)
                elif config.special_practice == SpecialPractice.operations_compare:
                    question = self._generate_operations_compare(config)
                # 四年级专项练习
                elif config.special_practice == SpecialPractice.decimal_add_sub_1:
                    question = self._generate_decimal_add_sub_1(config)
                elif config.special_practice == SpecialPractice.decimal_add_sub_2:
                    question = self._generate_decimal_add_sub_2(config)
                elif config.special_practice == SpecialPractice.decimal_rounding:
                    question = self._generate_decimal_rounding(config)
                elif config.special_practice == SpecialPractice.two_digit_mul_one:
                    question = self._generate_two_digit_mul_one(config)
                elif config.special_practice == SpecialPractice.hundreds_tens_mul_one:
                    question = self._generate_hundreds_tens_mul_one(config)
                elif config.special_practice == SpecialPractice.two_digit_mul_three_digit:
                    question = self._generate_two_digit_mul_three_digit(config)
                elif config.special_practice == SpecialPractice.tens_div_tens:
                    question = self._generate_tens_div_tens(config)
                elif config.special_practice == SpecialPractice.three_digit_div_tens:
                    question = self._generate_three_digit_div_tens(config)
                elif config.special_practice == SpecialPractice.three_digit_div_two_digit_g4:
                    question = self._generate_three_digit_div_two_digit_g4(config)
                elif config.special_practice == SpecialPractice.three_digit_div_two_digit_g4_2:
                    question = self._generate_three_digit_div_two_digit_g4_2(config)
                elif config.special_practice == SpecialPractice.tens_div_hundreds_tens:
                    question = self._generate_tens_div_hundreds_tens(config)
                elif config.special_practice == SpecialPractice.two_digit_four_operations:
                    question = self._generate_two_digit_four_operations(config)
                elif config.special_practice == SpecialPractice.within_1000_four_operations:
                    question = self._generate_within_1000_four_operations(config)
                elif config.special_practice == SpecialPractice.within_1000_bracket_operations:
                    question = self._generate_within_1000_bracket_operations(config)
                elif config.special_practice == SpecialPractice.within_1000_round_add:
                    question = self._generate_within_1000_round_add(config)
                elif config.special_practice == SpecialPractice.add_commutative_associative_1:
                    question = self._generate_add_commutative_associative_1(config)
                elif config.special_practice == SpecialPractice.add_commutative_associative_2:
                    question = self._generate_add_commutative_associative_2(config)
                elif config.special_practice == SpecialPractice.operation_laws:
                    question = self._generate_operation_laws(config)
                elif config.special_practice == SpecialPractice.mul_distributive_1:
                    question = self._generate_mul_distributive_1(config)
                elif config.special_practice == SpecialPractice.mul_distributive_2:
                    question = self._generate_mul_distributive_2(config)
                elif config.special_practice == SpecialPractice.approximate_wan_yi:
                    question = self._generate_approximate_wan_yi(config)
                elif config.special_practice == SpecialPractice.compare_within_1000_expressions:
                    question = self._generate_compare_within_1000_expressions(config)
                # 五年级专项练习
                elif config.special_practice == SpecialPractice.decimal_mul_within10:
                    question = self._generate_decimal_mul_within10(config)
                elif config.special_practice == SpecialPractice.decimal_mul_tens_hundreds:
                    question = self._generate_decimal_mul_tens_hundreds(config)
                elif config.special_practice == SpecialPractice.decimal_mul_div_mixed:
                    question = self._generate_decimal_mul_div_mixed(config)
                elif config.special_practice == SpecialPractice.decimal_mul_integer:
                    question = self._generate_decimal_mul_integer(config)
                elif config.special_practice == SpecialPractice.decimal_add_sub_mul_mixed:
                    question = self._generate_decimal_add_sub_mul_mixed(config)
                elif config.special_practice == SpecialPractice.decimal_div_round_int:
                    question = self._generate_decimal_div_round_int(config)
                elif config.special_practice == SpecialPractice.decimal_div_round_1:
                    question = self._generate_decimal_div_round_1(config)
                elif config.special_practice == SpecialPractice.decimal_div_round_2:
                    question = self._generate_decimal_div_round_2(config)
                elif config.special_practice == SpecialPractice.decimal_div_round_int_20:
                    question = self._generate_decimal_div_round_int_20(config)
                elif config.special_practice == SpecialPractice.parallelogram_area:
                    question = self._generate_parallelogram_area(config)
                elif config.special_practice == SpecialPractice.parallelogram_height:
                    question = self._generate_parallelogram_height(config)
                elif config.special_practice == SpecialPractice.parallelogram_side:
                    question = self._generate_parallelogram_side(config)
                elif config.special_practice == SpecialPractice.triangle_area:
                    question = self._generate_triangle_area(config)
                elif config.special_practice == SpecialPractice.triangle_height:
                    question = self._generate_triangle_height(config)
                elif config.special_practice == SpecialPractice.triangle_base:
                    question = self._generate_triangle_base(config)
                elif config.special_practice == SpecialPractice.trapezoid_area:
                    question = self._generate_trapezoid_area(config)
                elif config.special_practice == SpecialPractice.trapezoid_height:
                    question = self._generate_trapezoid_height(config)
                elif config.special_practice == SpecialPractice.trapezoid_bases_sum:
                    question = self._generate_trapezoid_bases_sum(config)
                elif config.special_practice == SpecialPractice.pi_mul_one_digit:
                    question = self._generate_pi_mul_one_digit(config)
                elif config.special_practice == SpecialPractice.pi_mul_two_digit:
                    question = self._generate_pi_mul_two_digit(config)
                # 六年级专项练习
                elif config.special_practice == SpecialPractice.decimal_to_percent:
                    question = self._generate_decimal_to_percent(config)
                elif config.special_practice == SpecialPractice.percent_to_decimal:
                    question = self._generate_percent_to_decimal(config)
                elif config.special_practice == SpecialPractice.circle_perimeter:
                    question = self._generate_circle_perimeter(config)
                elif config.special_practice == SpecialPractice.circle_area:
                    question = self._generate_circle_area(config)
                elif config.special_practice == SpecialPractice.cylinder_volume:
                    question = self._generate_cylinder_volume(config)
                elif config.special_practice == SpecialPractice.cone_volume:
                    question = self._generate_cone_volume(config)
                else:
                    question = self._generate_addition(config)
            elif config.question_format == QuestionFormat.fill_blank:
                question = self._generate_fill_blank(config)
            elif config.operation_type == OperationType.addition:
                question = self._generate_addition(config)
            elif config.operation_type == OperationType.subtraction:
                question = self._generate_subtraction(config)
            elif config.operation_type == OperationType.addition_subtraction:
                # 随机选择加法或减法
                if random.choice([True, False]):
                    question = self._generate_addition(config)
                else:
                    question = self._generate_subtraction(config)
            elif config.operation_type == OperationType.multiplication:
                question = self._generate_multiplication(config)
            elif config.operation_type == OperationType.division:
                question = self._generate_division(config)
            elif config.operation_type == OperationType.multiplication_division:
                # 随机选择乘法或除法
                if random.choice([True, False]):
                    question = self._generate_multiplication(config)
                else:
                    question = self._generate_division(config)
            elif config.operation_type == OperationType.mixed:
                # 四则混合运算
                question = self._generate_mixed(config)
            elif config.operation_type == OperationType.continuous_addition:
                # 连加
                question = self._generate_continuous_addition(config)
            elif config.operation_type == OperationType.continuous_subtraction:
                # 连减
                question = self._generate_continuous_subtraction(config)
            else:
                question = self._generate_addition(config)  # 默认加法

            # 去重检查
            if question.content not in used:
                used.add(question.content)
                return question

        # 如果尝试多次仍然重复，强制返回
        return question

    def _generate_addition(self, config: QuestionConfig) -> Question:
        """
        生成加法题
        确保: num1 + num2 <= max_value
        """
        max_value = self.RANGE_MAP[config.number_range]

        # 生成两个加数
        num1 = random.randint(1, max_value - 1)
        num2 = random.randint(1, max_value - num1)
        answer = num1 + num2

        return Question(
            index=0,
            content=f"{num1} + {num2}",
            answer=str(answer),
            difficulty=self._calculate_difficulty(num1, num2, max_value, "addition"),
            operation_type="addition"
        )

    def _generate_subtraction(self, config: QuestionConfig) -> Question:
        """
        生成减法题
        确保: num1 - num2 >= 0
        """
        max_value = self.RANGE_MAP[config.number_range]

        # 生成被减数和减数
        num1 = random.randint(1, max_value)
        num2 = random.randint(0, num1)  # 确保结果非负
        answer = num1 - num2

        return Question(
            index=0,
            content=f"{num1} - {num2}",
            answer=str(answer),
            difficulty=self._calculate_difficulty(num1, num2, max_value, "subtraction"),
            operation_type="subtraction"
        )

    def _generate_multiplication(self, config: QuestionConfig) -> Question:
        """生成乘法题"""
        max_value = self.RANGE_MAP[config.number_range]

        # 乘法表范围内
        num1 = random.randint(1, min(9, max_value))
        num2 = random.randint(1, min(9, max_value))

        # 确保结果不超过最大值
        while num1 * num2 > max_value:
            num1 = random.randint(1, min(9, max_value))
            num2 = random.randint(1, min(9, max_value))

        answer = num1 * num2

        return Question(
            index=0,
            content=f"{num1} × {num2}",
            answer=str(answer),
            difficulty=self._calculate_difficulty(num1, num2, max_value, "multiplication"),
            operation_type="multiplication"
        )

    def _generate_division(self, config: QuestionConfig) -> Question:
        """生成除法题（整除）"""
        max_value = self.RANGE_MAP[config.number_range]

        # 先生成除数和商
        divisor = random.randint(2, min(9, max_value))
        quotient = random.randint(1, max_value // divisor)

        # 计算被除数（确保整除）
        dividend = divisor * quotient

        return Question(
            index=0,
            content=f"{dividend} ÷ {divisor}",
            answer=str(quotient),
            difficulty=self._calculate_difficulty(dividend, divisor, max_value, "division"),
            operation_type="division"
        )

    def _generate_fill_blank(self, config: QuestionConfig) -> Question:
        """
        生成填空题
        格式: ( ) + 5 = 10 或 10 - ( ) = 5
        """
        max_value = self.RANGE_MAP[config.number_range]

        # 随机选择填空位置
        blank_position = random.choice(['first', 'second'])
        operation = random.choice(['+', '-'])

        if operation == '+':
            # 加法填空
            num2 = random.randint(1, max_value - 1)
            answer_val = random.randint(1, max_value - num2)
            result = answer_val + num2

            if blank_position == 'first':
                content = f"( ) + {num2} = {result}"
                answer = str(answer_val)
            else:
                content = f"{answer_val} + ( ) = {result}"
                answer = str(num2)
        else:
            # 减法填空
            num1 = random.randint(1, max_value)
            answer_val = random.randint(0, num1)
            result = num1 - answer_val

            if blank_position == 'first':
                content = f"( ) - {answer_val} = {result}"
                answer = str(num1)
            else:
                content = f"{num1} - ( ) = {result}"
                answer = str(answer_val)

        return Question(
            index=0,
            content=content,
            answer=answer,
            difficulty="medium",
            operation_type="fill_blank"
        )

    def _calculate_difficulty(self, num1: int, num2: int, max_value: int, operation: str) -> str:
        """
        计算题目难度

        规则:
        - 10以内不进位/退位: easy
        - 20以内进位/退位: medium
        - 更大数值: hard
        """
        if operation == "addition":
            result = num1 + num2
            if result <= 10:
                return "easy"
            elif result <= 20:
                # 检查是否进位
                if (num1 % 10) + (num2 % 10) >= 10:
                    return "medium"
                return "easy"
            else:
                return "hard"

        elif operation == "subtraction":
            if num1 <= 10:
                return "easy"
            elif num1 <= 20:
                # 检查是否退位
                if num1 % 10 < num2 % 10:
                    return "medium"
                return "easy"
            else:
                return "hard"

        elif operation in ["multiplication", "division"]:
            if max_value <= 20:
                return "easy"
            elif max_value <= 100:
                return "medium"
            else:
                return "hard"

        return "medium"

    def _generate_mixed(self, config: QuestionConfig) -> Question:
        """
        生成四则混合运算题
        格式: num1 op1 num2 op2 num3
        """
        max_value = self.RANGE_MAP[config.number_range]

        # 随机选择两个运算符
        ops = ['+', '-', '×', '÷']
        op1 = random.choice(ops)
        op2 = random.choice(ops)

        # 生成三个数字
        num1 = random.randint(1, min(max_value // 2, 20))
        num2 = random.randint(1, min(max_value // 2, 20))
        num3 = random.randint(1, min(max_value // 2, 20))

        # 计算结果(从左到右)
        if op1 == '+':
            temp = num1 + num2
        elif op1 == '-':
            temp = max(num1 - num2, 0)
        elif op1 == '×':
            temp = num1 * num2
        else:  # ÷
            # 确保整除
            num2 = random.randint(1, min(num1, 9))
            num1 = num2 * random.randint(1, min(max_value // num2, 9))
            temp = num1 // num2

        if op2 == '+':
            answer = temp + num3
        elif op2 == '-':
            answer = max(temp - num3, 0)
        elif op2 == '×':
            answer = temp * num3
        else:  # ÷
            # 确保整除
            num3 = random.randint(1, min(temp, 9)) if temp > 0 else 1
            temp = num3 * random.randint(1, min(max_value // num3, 9))
            answer = temp // num3

        content = f"{num1} {op1} {num2} {op2} {num3}"

        return Question(
            index=0,
            content=content,
            answer=str(answer),
            difficulty="hard",
            operation_type="mixed"
        )

    def _generate_continuous_addition(self, config: QuestionConfig) -> Question:
        """
        生成连加题
        格式: num1 + num2 + num3
        """
        max_value = self.RANGE_MAP[config.number_range]

        # 生成3个数，确保和不超过最大值
        num1 = random.randint(1, max_value // 3)
        num2 = random.randint(1, (max_value - num1) // 2)
        num3 = random.randint(1, max_value - num1 - num2)

        answer = num1 + num2 + num3

        return Question(
            index=0,
            content=f"{num1} + {num2} + {num3}",
            answer=str(answer),
            difficulty="medium",
            operation_type="continuous_addition"
        )

    def _generate_continuous_subtraction(self, config: QuestionConfig) -> Question:
        """
        生成连减题
        格式: num1 - num2 - num3
        """
        max_value = self.RANGE_MAP[config.number_range]

        # 生成3个数，确保结果非负
        num1 = random.randint(1, max_value)
        num2 = random.randint(0, num1 // 2)
        num3 = random.randint(0, num1 - num2)

        answer = num1 - num2 - num3

        return Question(
            index=0,
            content=f"{num1} - {num2} - {num3}",
            answer=str(answer),
            difficulty="medium",
            operation_type="continuous_subtraction"
        )

    def _generate_fill_blank_special(self, config: QuestionConfig) -> Question:
        """
        生成填括号专项练习
        格式: ( ) + 5 = 10 或 10 - ( ) = 5
        """
        max_value = self.RANGE_MAP[config.number_range]

        # 随机选择填空位置
        blank_position = random.choice(['first', 'second', 'result'])
        operation = random.choice(['+', '-'])

        if operation == '+':
            # 加法填空
            num1 = random.randint(1, max_value - 1)
            num2 = random.randint(1, max_value - num1)
            result = num1 + num2

            if blank_position == 'first':
                content = f"( ) + {num2} = {result}"
                answer = str(num1)
            elif blank_position == 'second':
                content = f"{num1} + ( ) = {result}"
                answer = str(num2)
            else:  # result
                content = f"{num1} + {num2} = ( )"
                answer = str(result)
        else:
            # 减法填空
            num1 = random.randint(1, max_value)
            num2 = random.randint(0, num1)
            result = num1 - num2

            if blank_position == 'first':
                content = f"( ) - {num2} = {result}"
                answer = str(num1)
            elif blank_position == 'second':
                content = f"{num1} - ( ) = {result}"
                answer = str(num2)
            else:  # result
                content = f"{num1} - {num2} = ( )"
                answer = str(result)

        return Question(
            index=0,
            content=content,
            answer=answer,
            difficulty="medium",
            operation_type="fill_blank"
        )

    def _generate_make_ten(self, config: QuestionConfig) -> Question:
        """
        生成凑10专项练习
        格式: ( ) + 7 = 10 或 10 - ( ) = 7
        """
        # 凑10练习固定目标为10
        target = 10

        # 随机选择加法或减法
        if random.choice([True, False]):
            # 加法凑10: ( ) + num = 10
            num = random.randint(1, 9)
            answer = target - num
            content = f"( ) + {num} = {target}"
        else:
            # 减法凑10: 10 - ( ) = num
            num = random.randint(1, 9)
            answer = target - num
            content = f"{target} - ( ) = {num}"

        return Question(
            index=0,
            content=content,
            answer=str(answer),
            difficulty="easy",
            operation_type="make_ten"
        )

    def _generate_carry_addition(self, config: QuestionConfig) -> Question:
        """
        生成进位加法专项练习
        确保个位相加 >= 10 (需要进位)
        """
        max_value = self.RANGE_MAP[config.number_range]

        # 进位加法最小需要11 (如: 9+2=11),所以最小范围是20
        if max_value < 20:
            max_value = 20

        # 生成策略: 先生成结果,再拆分成两个加数
        # 结果范围: 11到max_value (至少11才有进位)
        result = random.randint(11, max_value)

        # 拆分成两个数,确保个位相加>=10
        # 结果的个位
        result_ones = result % 10

        # 两个加数的个位之和应该等于 10 + result_ones (因为进位)
        # 例如: 结果是15, 个位是5, 则两个加数个位之和应该是15 (如 8+7=15, 进位后是5)
        ones_sum = 10 + result_ones

        # 随机选择第一个加数的个位 (必须让两者都在1-9范围内)
        # ones_sum = num1_ones + num2_ones
        # num1_ones范围: max(1, ones_sum-9) 到 min(9, ones_sum-1)
        min_num1_ones = max(1, ones_sum - 9)
        max_num1_ones = min(9, ones_sum - 1)

        # 确保范围有效
        if min_num1_ones > max_num1_ones:
            # 这种情况理论上不应该发生,但为了安全
            num1_ones = 5
            num2_ones = ones_sum - 5
        else:
            num1_ones = random.randint(min_num1_ones, max_num1_ones)
            num2_ones = ones_sum - num1_ones

        # 计算十位数 (result包含了进位的1)
        result_tens = result // 10
        # 两个加数的十位之和应该是 result_tens - 1 (因为个位进位贡献了1)
        tens_sum = result_tens - 1

        # 随机分配十位数
        if tens_sum > 0:
            num1_tens = random.randint(0, tens_sum)
            num2_tens = tens_sum - num1_tens
        else:
            # tens_sum <= 0, 两个数都是一位数
            num1_tens = 0
            num2_tens = 0

        num1 = num1_tens * 10 + num1_ones
        num2 = num2_tens * 10 + num2_ones
        answer = num1 + num2

        return Question(
            index=0,
            content=f"{num1} + {num2}",
            answer=str(answer),
            difficulty="medium",
            operation_type="carry_addition"
        )

    def _generate_borrow_subtraction(self, config: QuestionConfig) -> Question:
        """
        生成退位减法专项练习
        确保个位相减需要借位 (num1个位 < num2个位)
        """
        max_value = self.RANGE_MAP[config.number_range]

        # 退位减法最小需要11-2=9 (被减数至少11,减数个位比被减数个位大)
        if max_value < 20:
            max_value = 20

        # 生成策略: 先生成被减数(至少11),再生成减数
        # 被减数范围: 11到max_value
        num1 = random.randint(11, max_value)

        # 被减数个位
        num1_ones = num1 % 10
        num1_tens = num1 // 10

        # 减数个位必须大于被减数个位 (确保借位)
        # 如果被减数个位是9,无法生成更大的个位数,需要重新生成被减数
        # 为了避免死循环,我们在一开始就限制被减数个位为0-8
        if num1_ones == 9:
            # 重新生成一个个位不是9的被减数
            while num1_ones == 9:
                num1 = random.randint(11, max_value)
                num1_ones = num1 % 10
                num1_tens = num1 // 10

        # 现在num1_ones范围是0-8,所以num2_ones可以是(num1_ones+1)到9
        num2_ones = random.randint(num1_ones + 1, 9)

        # 计算减数的最大十位数
        # 减数必须 < 被减数,所以 num2 < num1
        # num2 = num2_tens * 10 + num2_ones < num1
        # num2_tens < (num1 - num2_ones) / 10
        max_num2_tens = (num1 - num2_ones - 1) // 10

        if max_num2_tens >= 0:
            num2_tens = random.randint(0, max_num2_tens)
        else:
            # 这种情况理论上不应该发生
            num2_tens = 0

        num2 = num2_tens * 10 + num2_ones
        answer = num1 - num2

        # 验证是否真的需要借位
        assert num1_ones < num2_ones, f"退位检查失败: {num1} - {num2}, num1_ones={num1_ones}, num2_ones={num2_ones}"

        return Question(
            index=0,
            content=f"{num1} - {num2}",
            answer=str(answer),
            difficulty="medium",
            operation_type="borrow_subtraction"
        )

    def _generate_compare(self, config: QuestionConfig) -> Question:
        """
        生成比大小专项练习
        格式: 3 + 5 ( ) 9 或 15 - 7 ( ) 10
        答案: > 或 < 或 =
        """
        max_value = self.RANGE_MAP[config.number_range]

        # 随机选择左边的运算类型
        left_operation = random.choice(['+', '-'])

        if left_operation == '+':
            num1 = random.randint(1, max_value // 2)
            num2 = random.randint(1, max_value // 2)
            left_result = num1 + num2
            left_expr = f"{num1} + {num2}"
        else:
            num1 = random.randint(1, max_value)
            num2 = random.randint(0, num1)
            left_result = num1 - num2
            left_expr = f"{num1} - {num2}"

        # 生成右边的数（可以是单个数或表达式）
        if random.choice([True, False]):
            # 右边是单个数
            right_num = random.randint(0, max_value)
            right_expr = str(right_num)
            right_result = right_num
        else:
            # 右边是表达式
            right_operation = random.choice(['+', '-'])
            if right_operation == '+':
                num3 = random.randint(1, max_value // 2)
                num4 = random.randint(1, max_value // 2)
                right_result = num3 + num4
                right_expr = f"{num3} + {num4}"
            else:
                num3 = random.randint(1, max_value)
                num4 = random.randint(0, num3)
                right_result = num3 - num4
                right_expr = f"{num3} - {num4}"

        # 确定比较符号
        if left_result > right_result:
            answer = ">"
        elif left_result < right_result:
            answer = "<"
        else:
            answer = "="

        content = f"{left_expr} ( ) {right_expr}"

        return Question(
            index=0,
            content=content,
            answer=answer,
            difficulty="medium",
            operation_type="compare"
        )

    # ==================== 一年级专项练习生成方法 ====================

    def _generate_within5_addition(self, config: QuestionConfig) -> Question:
        """
        生成5以内加法
        例: 2 + 3 = 5
        """
        num1 = random.randint(0, 5)
        num2 = random.randint(0, 5 - num1)
        answer = num1 + num2

        return Question(
            index=0,
            content=f"{num1} + {num2}",
            answer=str(answer),
            difficulty="easy",
            operation_type="within5_addition"
        )

    def _generate_within5_subtraction(self, config: QuestionConfig) -> Question:
        """
        生成5以内减法
        例: 4 - 2 = 2
        """
        num1 = random.randint(0, 5)
        num2 = random.randint(0, num1)
        answer = num1 - num2

        return Question(
            index=0,
            content=f"{num1} - {num2}",
            answer=str(answer),
            difficulty="easy",
            operation_type="within5_subtraction"
        )

    def _generate_within5_mixed(self, config: QuestionConfig) -> Question:
        """
        生成5以内加减法
        例: 2 + 3 = 5 或 4 - 2 = 2
        """
        if random.choice([True, False]):
            return self._generate_within5_addition(config)
        else:
            return self._generate_within5_subtraction(config)

    def _generate_within10_addition(self, config: QuestionConfig) -> Question:
        """
        生成10以内加法
        确保: 1 <= num1, num2 <= 9, num1 + num2 <= 10
        """
        # 生成两个加数,确保和不超过10
        num1 = random.randint(1, 9)
        num2 = random.randint(1, 10 - num1)
        answer = num1 + num2

        return Question(
            index=0,
            content=f"{num1} + {num2}",
            answer=str(answer),
            difficulty="easy",
            operation_type="within10_addition"
        )

    def _generate_within10_subtraction(self, config: QuestionConfig) -> Question:
        """
        生成10以内减法
        确保: 1 <= num1 <= 10, 0 <= num2 <= num1, num1 - num2 >= 0
        """
        num1 = random.randint(1, 10)
        num2 = random.randint(0, num1)
        answer = num1 - num2

        return Question(
            index=0,
            content=f"{num1} - {num2}",
            answer=str(answer),
            difficulty="easy",
            operation_type="within10_subtraction"
        )

    def _generate_within10_mixed(self, config: QuestionConfig) -> Question:
        """
        生成10以内加减法
        例: 6 + 3 = 9 或 6 - 3 = 3
        """
        if random.choice([True, False]):
            return self._generate_within10_addition(config)
        else:
            return self._generate_within10_subtraction(config)

    def _generate_within10_fill_blank(self, config: QuestionConfig) -> Question:
        """
        生成10以内填括号
        格式: ( ) + 3 = 7 或 8 - ( ) = 5
        """
        blank_position = random.choice(['first', 'second', 'result'])
        operation = random.choice(['+', '-'])

        if operation == '+':
            num1 = random.randint(1, 9)
            num2 = random.randint(1, 10 - num1)
            result = num1 + num2

            if blank_position == 'first':
                content = f"( ) + {num2} = {result}"
                answer = str(num1)
            elif blank_position == 'second':
                content = f"{num1} + ( ) = {result}"
                answer = str(num2)
            else:
                content = f"{num1} + {num2} = ( )"
                answer = str(result)
        else:
            num1 = random.randint(1, 10)
            num2 = random.randint(0, num1)
            result = num1 - num2

            if blank_position == 'first':
                content = f"( ) - {num2} = {result}"
                answer = str(num1)
            elif blank_position == 'second':
                content = f"{num1} - ( ) = {result}"
                answer = str(num2)
            else:
                content = f"{num1} - {num2} = ( )"
                answer = str(result)

        return Question(
            index=0,
            content=content,
            answer=answer,
            difficulty="medium",
            operation_type="within10_fill_blank"
        )

    def _generate_carry_addition_20(self, config: QuestionConfig) -> Question:
        """
        生成20以内进位加法
        确保: 两个一位数相加, 个位相加 >= 10, 11 <= 结果 <= 20
        """
        # 20以内进位加法: 两个一位数(1-9)相加,结果在11-18之间
        # 例如: 9+2=11, 9+9=18, 8+3=11等

        # 随机选择第一个数(2-9,确保有足够空间进位)
        num1 = random.randint(2, 9)

        # 第二个数必须让和>=11 且 <=20
        # num1 + num2 >= 11 => num2 >= 11-num1
        # num1 + num2 <= 20 => num2 <= 20-num1 (但num2最大是9)
        min_num2 = 11 - num1
        max_num2 = min(9, 20 - num1)

        # 如果范围无效,调整num1
        if min_num2 > max_num2:
            num1 = 9
            min_num2 = 2
            max_num2 = 9

        num2 = random.randint(min_num2, max_num2)
        answer = num1 + num2

        return Question(
            index=0,
            content=f"{num1} + {num2}",
            answer=str(answer),
            difficulty="medium",
            operation_type="carry_addition_20"
        )

    def _generate_borrow_subtraction_20(self, config: QuestionConfig) -> Question:
        """
        生成20以内退位减法
        确保: 11 <= num1 <= 20, num1个位 < num2个位
        """
        num1 = random.randint(11, 20)
        num1_ones = num1 % 10

        # 如果被减数个位是0,重新生成
        while num1_ones == 0:
            num1 = random.randint(11, 20)
            num1_ones = num1 % 10

        # 减数个位必须大于被减数个位
        num2_ones = random.randint(num1_ones + 1, 9) if num1_ones < 9 else 9

        # 20以内退位减法,减数一般是一位数
        num2 = num2_ones

        # 确保结果非负
        if num2 > num1:
            num2 = random.randint(num1_ones + 1, num1)

        answer = num1 - num2

        return Question(
            index=0,
            content=f"{num1} - {num2}",
            answer=str(answer),
            difficulty="medium",
            operation_type="borrow_subtraction_20"
        )

    def _generate_within20_no_carry_addition(self, config: QuestionConfig) -> Question:
        """
        生成20以内不进位加法
        确保: 个位相加 < 10, 结果 <= 20
        """
        # 生成第一个数(0-20)
        num1 = random.randint(0, 20)
        num1_ones = num1 % 10

        # 第二个数的个位必须 < 10 - num1_ones (确保不进位)
        max_num2_ones = 9 - num1_ones

        # 确保结果不超过20
        max_num2 = 20 - num1

        if max_num2_ones >= 0 and max_num2 > 0:
            # 生成第二个数
            num2_ones = random.randint(0, max_num2_ones)
            num2_tens = random.randint(0, min(1, max_num2 // 10))
            num2 = num2_tens * 10 + num2_ones

            # 确保不超过max_num2
            if num2 > max_num2:
                num2 = num2_ones
        else:
            num2 = 0

        answer = num1 + num2

        return Question(
            index=0,
            content=f"{num1} + {num2}",
            answer=str(answer),
            difficulty="easy",
            operation_type="within20_no_carry_addition"
        )

    def _generate_within20_no_borrow_subtraction(self, config: QuestionConfig) -> Question:
        """
        生成20以内不退位减法
        确保: num1个位 >= num2个位, 结果 >= 0
        """
        num1 = random.randint(1, 20)
        num1_ones = num1 % 10
        num1_tens = num1 // 10

        # 减数个位必须 <= 被减数个位
        num2_ones = random.randint(0, num1_ones)

        # 减数十位必须 <= 被减数十位
        num2_tens = random.randint(0, num1_tens)

        num2 = num2_tens * 10 + num2_ones

        # 确保num2 <= num1
        if num2 > num1:
            num2 = num2_ones

        answer = num1 - num2

        return Question(
            index=0,
            content=f"{num1} - {num2}",
            answer=str(answer),
            difficulty="easy",
            operation_type="within20_no_borrow_subtraction"
        )

    def _generate_within20_addition(self, config: QuestionConfig) -> Question:
        """
        生成20以内的加法(包括进位和不进位)
        例: 15 + 3 = 18 或 8 + 9 = 17
        """
        num1 = random.randint(1, 19)
        num2 = random.randint(1, 20 - num1)
        answer = num1 + num2

        return Question(
            index=0,
            content=f"{num1} + {num2}",
            answer=str(answer),
            difficulty="medium",
            operation_type="within20_addition"
        )

    def _generate_within20_subtraction(self, config: QuestionConfig) -> Question:
        """
        生成20以内的减法(包括退位和不退位)
        例: 15 - 3 = 12 或 15 - 7 = 8
        """
        num1 = random.randint(1, 20)
        num2 = random.randint(0, num1)
        answer = num1 - num2

        return Question(
            index=0,
            content=f"{num1} - {num2}",
            answer=str(answer),
            difficulty="medium",
            operation_type="within20_subtraction"
        )

    def _generate_within20_mixed(self, config: QuestionConfig) -> Question:
        """
        生成20以内的加减法
        例: 15 + 3 = 18 或 15 - 3 = 12
        """
        if random.choice([True, False]):
            return self._generate_within20_addition(config)
        else:
            return self._generate_within20_subtraction(config)

    def _generate_within20_fill_blank(self, config: QuestionConfig) -> Question:
        """
        生成20以内填括号
        格式: ( ) + 8 = 15 或 18 - ( ) = 9
        """
        blank_position = random.choice(['first', 'second', 'result'])
        operation = random.choice(['+', '-'])

        if operation == '+':
            num1 = random.randint(1, 19)
            num2 = random.randint(1, 20 - num1)
            result = num1 + num2

            if blank_position == 'first':
                content = f"( ) + {num2} = {result}"
                answer = str(num1)
            elif blank_position == 'second':
                content = f"{num1} + ( ) = {result}"
                answer = str(num2)
            else:
                content = f"{num1} + {num2} = ( )"
                answer = str(result)
        else:
            num1 = random.randint(1, 20)
            num2 = random.randint(0, num1)
            result = num1 - num2

            if blank_position == 'first':
                content = f"( ) - {num2} = {result}"
                answer = str(num1)
            elif blank_position == 'second':
                content = f"{num1} - ( ) = {result}"
                answer = str(num2)
            else:
                content = f"{num1} - {num2} = ( )"
                answer = str(result)

        return Question(
            index=0,
            content=content,
            answer=answer,
            difficulty="medium",
            operation_type="within20_fill_blank"
        )

    def _generate_tens_plus_ones(self, config: QuestionConfig) -> Question:
        """
        生成整十数加一位数
        格式: 30 + 5 = 35
        """
        tens = random.randint(1, 9) * 10  # 10, 20, 30, ..., 90
        ones = random.randint(1, 9)
        answer = tens + ones

        return Question(
            index=0,
            content=f"{tens} + {ones}",
            answer=str(answer),
            difficulty="easy",
            operation_type="tens_plus_ones"
        )

    def _generate_tens_minus_ones(self, config: QuestionConfig) -> Question:
        """
        生成整十数减一位数
        格式: 50 - 3 = 47
        """
        tens = random.randint(1, 9) * 10  # 10, 20, 30, ..., 90
        ones = random.randint(1, 9)
        answer = tens - ones

        return Question(
            index=0,
            content=f"{tens} - {ones}",
            answer=str(answer),
            difficulty="easy",
            operation_type="tens_minus_ones"
        )

    def _generate_tens_plus_tens(self, config: QuestionConfig) -> Question:
        """
        生成整十数加整十数
        格式: 20 + 30 = 50
        """
        tens1 = random.randint(1, 9) * 10
        tens2 = random.randint(1, 9) * 10
        answer = tens1 + tens2

        return Question(
            index=0,
            content=f"{tens1} + {tens2}",
            answer=str(answer),
            difficulty="easy",
            operation_type="tens_plus_tens"
        )

    def _generate_tens_minus_tens(self, config: QuestionConfig) -> Question:
        """
        生成整十数减整十数
        格式: 80 - 30 = 50
        """
        tens1 = random.randint(1, 9) * 10
        tens2 = random.randint(1, tens1 // 10) * 10
        answer = tens1 - tens2

        return Question(
            index=0,
            content=f"{tens1} - {tens2}",
            answer=str(answer),
            difficulty="easy",
            operation_type="tens_minus_tens"
        )

    def _generate_two_digit_plus_one(self, config: QuestionConfig) -> Question:
        """
        生成两位数加一位数(不进位)
        格式: 23 + 5 = 28
        """
        # 两位数
        num1 = random.randint(10, 99)
        num1_ones = num1 % 10

        # 一位数,确保不进位
        max_ones = 9 - num1_ones
        if max_ones > 0:
            num2 = random.randint(1, max_ones)
        else:
            num2 = 0

        answer = num1 + num2

        return Question(
            index=0,
            content=f"{num1} + {num2}",
            answer=str(answer),
            difficulty="easy",
            operation_type="two_digit_plus_one"
        )

    def _generate_two_digit_minus_one(self, config: QuestionConfig) -> Question:
        """
        生成两位数减一位数(不退位)
        格式: 28 - 5 = 23
        """
        # 两位数
        num1 = random.randint(10, 99)
        num1_ones = num1 % 10

        # 一位数,确保不退位
        if num1_ones > 0:
            num2 = random.randint(1, num1_ones)
        else:
            num2 = 0

        answer = num1 - num2

        return Question(
            index=0,
            content=f"{num1} - {num2}",
            answer=str(answer),
            difficulty="easy",
            operation_type="two_digit_minus_one"
        )

    def _generate_two_digit_plus_tens(self, config: QuestionConfig) -> Question:
        """
        生成两位数加整十数
        格式: 35 + 20 = 55
        """
        num1 = random.randint(10, 89)  # 确保加整十数后不超过100
        num2 = random.randint(1, (99 - num1) // 10) * 10
        answer = num1 + num2

        return Question(
            index=0,
            content=f"{num1} + {num2}",
            answer=str(answer),
            difficulty="easy",
            operation_type="two_digit_plus_tens"
        )

    def _generate_two_digit_minus_tens(self, config: QuestionConfig) -> Question:
        """
        生成两位数减整十数
        格式: 68 - 30 = 38
        """
        num1 = random.randint(10, 99)
        max_tens = (num1 // 10) * 10
        num2 = random.randint(1, max_tens // 10) * 10 if max_tens > 0 else 0
        answer = num1 - num2

        return Question(
            index=0,
            content=f"{num1} - {num2}",
            answer=str(answer),
            difficulty="easy",
            operation_type="two_digit_minus_tens"
        )

    def _generate_continuous_add_special(self, config: QuestionConfig) -> Question:
        """
        生成连加专项练习(一年级,20以内)
        格式: 5 + 3 + 7 = 15
        """
        # 生成3个数,确保和不超过20
        num1 = random.randint(1, 18)
        num2 = random.randint(1, 19 - num1)
        num3 = random.randint(1, 20 - num1 - num2)

        answer = num1 + num2 + num3

        return Question(
            index=0,
            content=f"{num1} + {num2} + {num3}",
            answer=str(answer),
            difficulty="medium",
            operation_type="continuous_add"
        )

    def _generate_continuous_subtract_special(self, config: QuestionConfig) -> Question:
        """
        生成连减专项练习(一年级,20以内)
        格式: 15 - 5 - 3 = 7
        """
        # 生成3个数,确保结果非负
        num1 = random.randint(3, 20)
        num2 = random.randint(1, num1 - 1)
        num3 = random.randint(1, num1 - num2)

        answer = num1 - num2 - num3

        return Question(
            index=0,
            content=f"{num1} - {num2} - {num3}",
            answer=str(answer),
            difficulty="medium",
            operation_type="continuous_subtract"
        )

    # ==================== 二年级专项练习生成方法 ====================

    def _generate_two_digit_add_two_digit(self, config: QuestionConfig) -> Question:
        """
        两位数加两位数的加法（和在一百以内的）
        例: 32 + 44 = 76
        """
        # 确保和在100以内,所以num1最大90
        num1 = random.randint(10, 90)
        max_num2 = 100 - num1
        num2 = random.randint(10, max_num2)
        answer = num1 + num2

        return Question(
            index=0,
            content=f"{num1} + {num2}",
            answer=str(answer),
            difficulty="medium",
            operation_type="two_digit_add_two_digit"
        )

    def _generate_two_digit_sub_two_digit(self, config: QuestionConfig) -> Question:
        """
        两位数减两位数的减法
        例: 65 - 17 = 48
        """
        num1 = random.randint(10, 99)
        num2 = random.randint(10, num1)
        answer = num1 - num2

        return Question(
            index=0,
            content=f"{num1} - {num2}",
            answer=str(answer),
            difficulty="medium",
            operation_type="two_digit_sub_two_digit"
        )

    def _generate_tens_sub_two_digit(self, config: QuestionConfig) -> Question:
        """
        整十数减两位数的减法
        例: 70 - 24 = 46
        """
        num1 = random.randint(2, 9) * 10  # 20-90的整十数
        num2 = random.randint(10, num1)
        answer = num1 - num2

        return Question(
            index=0,
            content=f"{num1} - {num2}",
            answer=str(answer),
            difficulty="medium",
            operation_type="tens_sub_two_digit"
        )

    def _generate_two_digit_mixed(self, config: QuestionConfig) -> Question:
        """
        两位数的加减法(混合)
        例: 32 + 44 = 76 或 65 - 17 = 48
        """
        if random.choice([True, False]):
            return self._generate_two_digit_add_two_digit(config)
        else:
            return self._generate_two_digit_sub_two_digit(config)

    def _generate_multiplication_within6(self, config: QuestionConfig) -> Question:
        """
        6以内的乘法口诀
        例: 3 × 5 = 15
        """
        num1 = random.randint(1, 6)
        num2 = random.randint(1, 6)
        answer = num1 * num2

        return Question(
            index=0,
            content=f"{num1} × {num2}",
            answer=str(answer),
            difficulty="easy",
            operation_type="multiplication_within6"
        )

    def _generate_multiplication_within9(self, config: QuestionConfig) -> Question:
        """
        9以内的乘法口诀
        例: 7 × 8 = 56
        """
        num1 = random.randint(1, 9)
        num2 = random.randint(1, 9)
        answer = num1 * num2

        return Question(
            index=0,
            content=f"{num1} × {num2}",
            answer=str(answer),
            difficulty="medium",
            operation_type="multiplication_within9"
        )

    def _generate_division_within6(self, config: QuestionConfig) -> Question:
        """
        6以内的表内除法
        例: 36 ÷ 6 = 6
        """
        divisor = random.randint(2, 6)
        quotient = random.randint(1, 6)
        dividend = divisor * quotient

        return Question(
            index=0,
            content=f"{dividend} ÷ {divisor}",
            answer=str(quotient),
            difficulty="easy",
            operation_type="division_within6"
        )

    def _generate_division_within9(self, config: QuestionConfig) -> Question:
        """
        9以内的表内除法
        例: 81 ÷ 9 = 9
        """
        divisor = random.randint(2, 9)
        quotient = random.randint(1, 9)
        dividend = divisor * quotient

        return Question(
            index=0,
            content=f"{dividend} ÷ {divisor}",
            answer=str(quotient),
            difficulty="medium",
            operation_type="division_within9"
        )

    def _generate_mul_div_within6(self, config: QuestionConfig) -> Question:
        """
        6以内的表内乘除法
        例: 2 × 2 = 4 或 16 ÷ 4 = 4
        """
        if random.choice([True, False]):
            return self._generate_multiplication_within6(config)
        else:
            return self._generate_division_within6(config)

    def _generate_mul_div_within9(self, config: QuestionConfig) -> Question:
        """
        9以内的表内乘除法
        例: 4 × 2 = 8 或 24 ÷ 8 = 3
        """
        if random.choice([True, False]):
            return self._generate_multiplication_within9(config)
        else:
            return self._generate_division_within9(config)

    def _generate_thousands_addition(self, config: QuestionConfig) -> Question:
        """
        整千数的加法（和在一万以内的）
        例: 4000 + 2000 = 6000
        """
        num1 = random.randint(1, 9) * 1000
        max_num2 = min(9000, 10000 - num1)
        num2 = random.randint(1, max_num2 // 1000) * 1000
        answer = num1 + num2

        return Question(
            index=0,
            content=f"{num1} + {num2}",
            answer=str(answer),
            difficulty="easy",
            operation_type="thousands_addition"
        )

    def _generate_thousands_subtraction(self, config: QuestionConfig) -> Question:
        """
        整千数的减法
        例: 4000 - 2000 = 2000
        """
        num1 = random.randint(2, 9) * 1000
        num2 = random.randint(1, num1 // 1000) * 1000
        answer = num1 - num2

        return Question(
            index=0,
            content=f"{num1} - {num2}",
            answer=str(answer),
            difficulty="easy",
            operation_type="thousands_subtraction"
        )

    def _generate_thousands_mixed(self, config: QuestionConfig) -> Question:
        """
        整千数的加减法
        例: 4000 + 2000 = 6000 或 4000 - 2000 = 2000
        """
        if random.choice([True, False]):
            return self._generate_thousands_addition(config)
        else:
            return self._generate_thousands_subtraction(config)

    def _generate_tens_carry_addition(self, config: QuestionConfig) -> Question:
        """
        整十数加整十数的加法（进位的）
        例: 80 + 60 = 140
        """
        # 确保进位,即结果 >= 100
        num1 = random.randint(5, 9) * 10
        min_num2 = ((100 - num1) // 10 + 1) * 10
        num2 = random.randint(min_num2 // 10, 9) * 10
        answer = num1 + num2

        return Question(
            index=0,
            content=f"{num1} + {num2}",
            answer=str(answer),
            difficulty="medium",
            operation_type="tens_carry_addition"
        )

    def _generate_tens_borrow_subtraction(self, config: QuestionConfig) -> Question:
        """
        整十数减整十数的减法（退位的）
        例: 130 - 60 = 70
        """
        # 被减数 >= 100
        num1 = random.randint(10, 19) * 10
        num2 = random.randint(1, 9) * 10
        answer = num1 - num2

        return Question(
            index=0,
            content=f"{num1} - {num2}",
            answer=str(answer),
            difficulty="medium",
            operation_type="tens_borrow_subtraction"
        )

    def _generate_tens_mixed_over100(self, config: QuestionConfig) -> Question:
        """
        整十数加减法（和超过一百的,退位的）
        例: 120 - 40 = 80 或 20 + 80 = 100
        """
        if random.choice([True, False]):
            # 加法,确保结果 >= 100
            num1 = random.randint(5, 9) * 10
            min_num2 = ((100 - num1) // 10 + 1) * 10
            num2 = random.randint(min_num2 // 10, 9) * 10
            answer = num1 + num2
            content = f"{num1} + {num2}"
        else:
            # 减法,被减数 >= 100
            num1 = random.randint(10, 19) * 10
            num2 = random.randint(1, 9) * 10
            answer = num1 - num2
            content = f"{num1} - {num2}"

        return Question(
            index=0,
            content=content,
            answer=str(answer),
            difficulty="medium",
            operation_type="tens_mixed_over100"
        )

    def _generate_hundreds_carry_addition(self, config: QuestionConfig) -> Question:
        """
        整百数加整百数的加法（进位的）
        例: 800 + 600 = 1400
        """
        # 确保进位,即结果 >= 1000
        num1 = random.randint(5, 9) * 100
        min_num2 = ((1000 - num1) // 100 + 1) * 100
        num2 = random.randint(min_num2 // 100, 9) * 100
        answer = num1 + num2

        return Question(
            index=0,
            content=f"{num1} + {num2}",
            answer=str(answer),
            difficulty="medium",
            operation_type="hundreds_carry_addition"
        )

    def _generate_hundreds_borrow_subtraction(self, config: QuestionConfig) -> Question:
        """
        整百数减整百数的减法（退位的）
        例: 1300 - 600 = 700
        """
        # 被减数 >= 1000
        num1 = random.randint(10, 19) * 100
        num2 = random.randint(1, 9) * 100
        answer = num1 - num2

        return Question(
            index=0,
            content=f"{num1} - {num2}",
            answer=str(answer),
            difficulty="medium",
            operation_type="hundreds_borrow_subtraction"
        )

    def _generate_hundreds_mixed_over1000(self, config: QuestionConfig) -> Question:
        """
        整百数加减法（和超过一千的,退位的）
        例: 1500 - 1300 = 200
        """
        if random.choice([True, False]):
            # 加法,确保结果 >= 1000
            num1 = random.randint(5, 9) * 100
            min_num2 = ((1000 - num1) // 100 + 1) * 100
            num2 = random.randint(min_num2 // 100, 9) * 100
            answer = num1 + num2
            content = f"{num1} + {num2}"
        else:
            # 减法,被减数 >= 1000
            num1 = random.randint(10, 19) * 100
            num2 = random.randint(1, 9) * 100
            answer = num1 - num2
            content = f"{num1} - {num2}"

        return Question(
            index=0,
            content=content,
            answer=str(answer),
            difficulty="medium",
            operation_type="hundreds_mixed_over1000"
        )

    def _generate_three_digit_tail0_addition(self, config: QuestionConfig) -> Question:
        """
        尾数是0三位数加法（和在一千以内的）
        例: 180 + 710 = 890
        """
        num1 = random.randint(10, 99) * 10
        max_num2 = min(990, 1000 - num1)
        num2 = random.randint(10, max_num2 // 10) * 10
        answer = num1 + num2

        return Question(
            index=0,
            content=f"{num1} + {num2}",
            answer=str(answer),
            difficulty="medium",
            operation_type="three_digit_tail0_addition"
        )

    def _generate_three_digit_tail0_subtraction(self, config: QuestionConfig) -> Question:
        """
        尾数是0三位数减法（退位的）
        例: 820 - 520 = 300
        """
        num1 = random.randint(10, 99) * 10
        num2 = random.randint(1, num1 // 10) * 10
        answer = num1 - num2

        return Question(
            index=0,
            content=f"{num1} - {num2}",
            answer=str(answer),
            difficulty="medium",
            operation_type="three_digit_tail0_subtraction"
        )

    def _generate_three_digit_tail0_mixed(self, config: QuestionConfig) -> Question:
        """
        尾数是0三位数加减法
        例: 210 + 390 = 600 或 200 - 180 = 20
        """
        if random.choice([True, False]):
            return self._generate_three_digit_tail0_addition(config)
        else:
            return self._generate_three_digit_tail0_subtraction(config)

    def _generate_mul_add_mixed(self, config: QuestionConfig) -> Question:
        """
        表内乘加混合
        例: 4 × 7 + 3 = 31
        """
        num1 = random.randint(2, 9)
        num2 = random.randint(2, 9)
        num3 = random.randint(1, 9)
        answer = num1 * num2 + num3

        return Question(
            index=0,
            content=f"{num1} × {num2} + {num3}",
            answer=str(answer),
            difficulty="hard",
            operation_type="mul_add_mixed"
        )

    def _generate_same_number_continuous_add(self, config: QuestionConfig) -> Question:
        """
        10以内相同整数连加
        例: 6 + 6 + 6 + 6 = 24
        """
        num = random.randint(2, 9)
        count = random.randint(3, 5)  # 3-5个相同的数相加
        answer = num * count

        content = " + ".join([str(num)] * count)

        return Question(
            index=0,
            content=content,
            answer=str(answer),
            difficulty="medium",
            operation_type="same_number_continuous_add"
        )

    def _generate_div_add_mixed(self, config: QuestionConfig) -> Question:
        """
        10以内除法加法混合运算
        例: 48 ÷ 6 + 3 = 11
        """
        divisor = random.randint(2, 9)
        quotient = random.randint(2, 9)
        dividend = divisor * quotient
        num3 = random.randint(1, 9)
        answer = quotient + num3

        return Question(
            index=0,
            content=f"{dividend} ÷ {divisor} + {num3}",
            answer=str(answer),
            difficulty="hard",
            operation_type="div_add_mixed"
        )

    def _generate_continuous_multiplication(self, config: QuestionConfig) -> Question:
        """
        10以内整数连乘
        例: 3 × 2 × 7 = 42
        """
        num1 = random.randint(2, 9)
        num2 = random.randint(2, 9)
        num3 = random.randint(2, 9)
        answer = num1 * num2 * num3

        return Question(
            index=0,
            content=f"{num1} × {num2} × {num3}",
            answer=str(answer),
            difficulty="hard",
            operation_type="continuous_multiplication"
        )

    def _generate_continuous_division(self, config: QuestionConfig) -> Question:
        """
        10以内整数连除
        例: 54 ÷ 9 ÷ 1 = 6
        """
        # 从最后往前构造,确保能整除
        divisor2 = random.randint(2, 9)
        quotient2 = random.randint(1, 9)
        middle = divisor2 * quotient2

        divisor1 = random.randint(2, 9)
        dividend = divisor1 * middle

        answer = quotient2

        return Question(
            index=0,
            content=f"{dividend} ÷ {divisor1} ÷ {divisor2}",
            answer=str(answer),
            difficulty="hard",
            operation_type="continuous_division"
        )

    def _generate_mul_div_mixed_within10(self, config: QuestionConfig) -> Question:
        """
        10以内整数乘除混合运算
        例: 10 ÷ 5 × 8 = 16
        """
        if random.choice([True, False]):
            # 先除后乘
            divisor = random.randint(2, 9)
            quotient = random.randint(2, 9)
            dividend = divisor * quotient
            multiplier = random.randint(2, 9)
            answer = quotient * multiplier
            content = f"{dividend} ÷ {divisor} × {multiplier}"
        else:
            # 先乘后除
            num1 = random.randint(2, 9)
            num2 = random.randint(2, 9)
            product = num1 * num2
            divisor = random.randint(2, 9)
            # 确保能整除
            dividend = product * divisor
            answer = product
            content = f"{num1} × {num2} ÷ {divisor}"

        return Question(
            index=0,
            content=content,
            answer=str(answer),
            difficulty="hard",
            operation_type="mul_div_mixed_within10"
        )

    def _generate_length_unit_conversion(self, config: QuestionConfig) -> Question:
        """
        长度单位认识（米,厘米）
        例: 3米 = ?厘米 答案: 300
        """
        meters = random.randint(1, 10)
        answer = meters * 100

        return Question(
            index=0,
            content=f"{meters}米 = ( )厘米",
            answer=str(answer),
            difficulty="easy",
            operation_type="length_unit_conversion"
        )

    def _generate_time_unit_conversion(self, config: QuestionConfig) -> Question:
        """
        时间单位换算
        例: 1分19秒 = ?秒 答案: 79
        """
        minutes = random.randint(1, 5)
        seconds = random.randint(0, 59)
        answer = minutes * 60 + seconds

        if seconds == 0:
            content = f"{minutes}分 = ( )秒"
        else:
            content = f"{minutes}分{seconds}秒 = ( )秒"

        return Question(
            index=0,
            content=content,
            answer=str(answer),
            difficulty="easy",
            operation_type="time_unit_conversion"
        )

    def _generate_time_comparison(self, config: QuestionConfig) -> Question:
        """
        时间大小比较
        例: 50秒 ( ) 4分
        """
        # 生成左边的时间(秒)
        left_seconds = random.randint(10, 300)

        # 生成右边的时间(分钟)
        right_minutes = random.randint(1, 5)
        right_seconds_total = right_minutes * 60

        # 确定比较符号
        if left_seconds > right_seconds_total:
            answer = ">"
        elif left_seconds < right_seconds_total:
            answer = "<"
        else:
            answer = "="

        return Question(
            index=0,
            content=f"{left_seconds}秒 ( ) {right_minutes}分",
            answer=answer,
            difficulty="medium",
            operation_type="time_comparison"
        )

    def _generate_division_with_remainder(self, config: QuestionConfig) -> Question:
        """
        有余数的除法
        例: 11 ÷ 6 = ?余? 答案: 1余5
        """
        divisor = random.randint(2, 9)
        quotient = random.randint(1, 9)
        remainder = random.randint(1, divisor - 1)  # 余数必须小于除数
        dividend = divisor * quotient + remainder

        return Question(
            index=0,
            content=f"{dividend} ÷ {divisor} = ( )余( )",
            answer=f"{quotient}余{remainder}",
            difficulty="medium",
            operation_type="division_with_remainder"
        )

    def _generate_bracket_mixed_operation(self, config: QuestionConfig) -> Question:
        """
        含有小括号的混合运算
        例: (79 - 76) × 8 = 24 或 (47 - 29) ÷ 6 = 3
        """
        if random.choice([True, False]):
            # 括号内减法,括号外乘法
            num1 = random.randint(20, 99)
            num2 = random.randint(10, num1 - 1)
            diff = num1 - num2
            multiplier = random.randint(2, 9)
            answer = diff * multiplier
            content = f"({num1} - {num2}) × {multiplier}"
        else:
            # 括号内减法,括号外除法
            divisor = random.randint(2, 9)
            quotient = random.randint(2, 9)
            diff = divisor * quotient

            # 生成括号内的两个数
            num1 = random.randint(diff + 10, diff + 50)
            num2 = num1 - diff

            answer = quotient
            content = f"({num1} - {num2}) ÷ {divisor}"

        return Question(
            index=0,
            content=content,
            answer=str(answer),
            difficulty="hard",
            operation_type="bracket_mixed_operation"
        )

    # ===== 三年级专项练习 =====
    def _generate_two_digit_add_over100(self, config: QuestionConfig) -> Question:
        """
        两位数加两位数(含和超过一百的)
        例: 67 + 58 = 125
        """
        # 确保和超过100
        num1 = random.randint(50, 99)
        num2 = random.randint(101 - num1, 99)
        answer = num1 + num2

        return Question(
            index=0,
            content=f"{num1} + {num2}",
            answer=str(answer),
            difficulty="medium",
            operation_type="two_digit_add_over100"
        )

    def _generate_three_digit_add_three_digit(self, config: QuestionConfig) -> Question:
        """
        三位数加三位数(含连续进位)
        例: 678 + 245 = 923
        """
        num1 = random.randint(100, 999)
        num2 = random.randint(100, 999)
        answer = num1 + num2

        return Question(
            index=0,
            content=f"{num1} + {num2}",
            answer=str(answer),
            difficulty="hard",
            operation_type="three_digit_add_three_digit"
        )

    def _generate_three_digit_sub_three_digit(self, config: QuestionConfig) -> Question:
        """
        三位数减三位数(含连续退位)
        例: 512 - 378 = 134
        """
        num1 = random.randint(100, 999)
        num2 = random.randint(100, num1)
        answer = num1 - num2

        return Question(
            index=0,
            content=f"{num1} - {num2}",
            answer=str(answer),
            difficulty="hard",
            operation_type="three_digit_sub_three_digit"
        )

    def _generate_hundreds_sub_three_digit(self, config: QuestionConfig) -> Question:
        """
        整百数减三位数
        例: 500 - 234 = 266
        """
        num1 = random.randint(1, 9) * 100
        num2 = random.randint(100, num1 - 1)
        answer = num1 - num2

        return Question(
            index=0,
            content=f"{num1} - {num2}",
            answer=str(answer),
            difficulty="medium",
            operation_type="hundreds_sub_three_digit"
        )

    def _generate_three_digit_mixed(self, config: QuestionConfig) -> Question:
        """
        三位数的加减法
        例: 456 + 321 或 654 - 234
        """
        if random.choice([True, False]):
            return self._generate_three_digit_add_three_digit(config)
        else:
            return self._generate_three_digit_sub_three_digit(config)

    def _generate_one_digit_mul_tens(self, config: QuestionConfig) -> Question:
        """
        一位数乘整十数
        例: 3 × 40 = 120
        """
        num1 = random.randint(1, 9)
        num2 = random.randint(1, 9) * 10
        answer = num1 * num2

        return Question(
            index=0,
            content=f"{num1} × {num2}",
            answer=str(answer),
            difficulty="easy",
            operation_type="one_digit_mul_tens"
        )

    def _generate_one_digit_mul_two_digit(self, config: QuestionConfig) -> Question:
        """
        一位数乘两位数
        例: 7 × 23 = 161
        """
        num1 = random.randint(1, 9)
        num2 = random.randint(10, 99)
        answer = num1 * num2

        return Question(
            index=0,
            content=f"{num1} × {num2}",
            answer=str(answer),
            difficulty="medium",
            operation_type="one_digit_mul_two_digit"
        )

    def _generate_one_digit_mul_three_digit(self, config: QuestionConfig) -> Question:
        """
        一位数乘三位数
        例: 4 × 123 = 492
        """
        num1 = random.randint(1, 9)
        num2 = random.randint(100, 999)
        answer = num1 * num2

        return Question(
            index=0,
            content=f"{num1} × {num2}",
            answer=str(answer),
            difficulty="hard",
            operation_type="one_digit_mul_three_digit"
        )

    def _generate_three_digit_tail0_mul(self, config: QuestionConfig) -> Question:
        """
        尾数是0的三位数乘法
        例: 120 × 30 = 3600
        """
        num1 = random.randint(10, 99) * 10
        num2 = random.randint(1, 9) * 10
        answer = num1 * num2

        return Question(
            index=0,
            content=f"{num1} × {num2}",
            answer=str(answer),
            difficulty="medium",
            operation_type="three_digit_tail0_mul"
        )

    def _generate_one_digit_div_tens_hundreds(self, config: QuestionConfig) -> Question:
        """
        一位数除整十整百数
        例: 80 ÷ 4 = 20 或 600 ÷ 3 = 200
        """
        divisor = random.randint(2, 9)
        if random.choice([True, False]):
            # 整十数
            quotient = random.randint(1, 9)
            dividend = divisor * quotient * 10
        else:
            # 整百数
            quotient = random.randint(1, 9)
            dividend = divisor * quotient * 100

        answer = dividend // divisor

        return Question(
            index=0,
            content=f"{dividend} ÷ {divisor}",
            answer=str(answer),
            difficulty="easy",
            operation_type="one_digit_div_tens_hundreds"
        )

    def _generate_one_digit_div_two_digit(self, config: QuestionConfig) -> Question:
        """
        一位数除两位数
        例: 48 ÷ 4 = 12
        """
        divisor = random.randint(2, 9)
        quotient = random.randint(10, 99)
        dividend = divisor * quotient

        return Question(
            index=0,
            content=f"{dividend} ÷ {divisor}",
            answer=str(quotient),
            difficulty="medium",
            operation_type="one_digit_div_two_digit"
        )

    def _generate_one_digit_div_three_digit(self, config: QuestionConfig) -> Question:
        """
        一位数除三位数
        例: 456 ÷ 3 = 152
        """
        divisor = random.randint(2, 9)
        quotient = random.randint(100, 999)
        dividend = divisor * quotient

        return Question(
            index=0,
            content=f"{dividend} ÷ {divisor}",
            answer=str(quotient),
            difficulty="hard",
            operation_type="one_digit_div_three_digit"
        )

    def _generate_one_digit_div_with_remainder(self, config: QuestionConfig) -> Question:
        """
        有余数的除数是一位数除法
        例: 25 ÷ 4 = 6...1
        """
        divisor = random.randint(2, 9)
        quotient = random.randint(1, 20)
        remainder = random.randint(1, divisor - 1)
        dividend = divisor * quotient + remainder

        return Question(
            index=0,
            content=f"{dividend} ÷ {divisor}",
            answer=f"{quotient}...{remainder}",
            difficulty="medium",
            operation_type="one_digit_div_with_remainder"
        )

    def _generate_one_digit_div_decimal(self, config: QuestionConfig) -> Question:
        """
        余数有一位小数的除法
        例: 25 ÷ 4 = 6.2 (转换为小数)
        """
        divisor = random.randint(2, 9)
        quotient_int = random.randint(1, 20)
        # 生成一位小数的余数
        remainder = random.randint(1, divisor - 1)
        dividend = divisor * quotient_int + remainder

        # 计算小数结果
        decimal_part = (remainder * 10) // divisor
        answer = f"{quotient_int}.{decimal_part}"

        return Question(
            index=0,
            content=f"{dividend} ÷ {divisor}",
            answer=answer,
            difficulty="hard",
            operation_type="one_digit_div_decimal"
        )

    def _generate_tens_mul_tens(self, config: QuestionConfig) -> Question:
        """
        整十数乘整十数
        例: 30 × 40 = 1200
        """
        num1 = random.randint(1, 9) * 10
        num2 = random.randint(1, 9) * 10
        answer = num1 * num2

        return Question(
            index=0,
            content=f"{num1} × {num2}",
            answer=str(answer),
            difficulty="easy",
            operation_type="tens_mul_tens"
        )

    def _generate_hundreds_mul_tens(self, config: QuestionConfig) -> Question:
        """
        整百数乘整十数
        例: 300 × 20 = 6000
        """
        num1 = random.randint(1, 9) * 100
        num2 = random.randint(1, 9) * 10
        answer = num1 * num2

        return Question(
            index=0,
            content=f"{num1} × {num2}",
            answer=str(answer),
            difficulty="medium",
            operation_type="hundreds_mul_tens"
        )

    def _generate_tens_mul_two_digit(self, config: QuestionConfig) -> Question:
        """
        整十数乘两位数
        例: 30 × 24 = 720
        """
        num1 = random.randint(1, 9) * 10
        num2 = random.randint(10, 99)
        answer = num1 * num2

        return Question(
            index=0,
            content=f"{num1} × {num2}",
            answer=str(answer),
            difficulty="medium",
            operation_type="tens_mul_two_digit"
        )

    def _generate_two_digit_mul_two_digit(self, config: QuestionConfig) -> Question:
        """
        两位数乘两位数
        例: 23 × 45 = 1035
        """
        num1 = random.randint(10, 99)
        num2 = random.randint(10, 99)
        answer = num1 * num2

        return Question(
            index=0,
            content=f"{num1} × {num2}",
            answer=str(answer),
            difficulty="hard",
            operation_type="two_digit_mul_two_digit"
        )

    def _generate_rectangle_square_perimeter(self, config: QuestionConfig) -> Question:
        """
        长方形、正方形周长计算
        例: 长方形长5米,宽3米,周长=? 或 正方形边长4米,周长=?
        """
        if random.choice([True, False]):
            # 长方形
            length = random.randint(5, 20)
            width = random.randint(3, length - 1)
            perimeter = 2 * (length + width)
            content = f"长方形长{length}米,宽{width}米,周长"
        else:
            # 正方形
            side = random.randint(5, 20)
            perimeter = 4 * side
            content = f"正方形边长{side}米,周长"

        return Question(
            index=0,
            content=content,
            answer=f"{perimeter}米",
            difficulty="medium",
            operation_type="rectangle_square_perimeter"
        )

    def _generate_perimeter_to_side(self, config: QuestionConfig) -> Question:
        """
        根据周长求长方形长或宽、正方形边长
        例: 正方形周长20米,边长=? 或 长方形周长24米,长8米,宽=?
        """
        if random.choice([True, False]):
            # 正方形
            side = random.randint(5, 20)
            perimeter = 4 * side
            content = f"正方形周长{perimeter}米,边长"
            answer = f"{side}米"
        else:
            # 长方形
            length = random.randint(5, 20)
            width = random.randint(3, length - 1)
            perimeter = 2 * (length + width)
            if random.choice([True, False]):
                content = f"长方形周长{perimeter}米,长{length}米,宽"
                answer = f"{width}米"
            else:
                content = f"长方形周长{perimeter}米,宽{width}米,长"
                answer = f"{length}米"

        return Question(
            index=0,
            content=content,
            answer=answer,
            difficulty="medium",
            operation_type="perimeter_to_side"
        )

    def _generate_rectangle_square_area(self, config: QuestionConfig) -> Question:
        """
        长方形、正方形面积计算
        例: 长方形长5米,宽3米,面积=? 或 正方形边长4米,面积=?
        """
        if random.choice([True, False]):
            # 长方形
            length = random.randint(5, 20)
            width = random.randint(3, length - 1)
            area = length * width
            content = f"长方形长{length}米,宽{width}米,面积"
        else:
            # 正方形
            side = random.randint(5, 20)
            area = side * side
            content = f"正方形边长{side}米,面积"

        return Question(
            index=0,
            content=content,
            answer=f"{area}平方米",
            difficulty="medium",
            operation_type="rectangle_square_area"
        )

    def _generate_area_to_side(self, config: QuestionConfig) -> Question:
        """
        根据面积求长方形长或宽、正方形边长
        例: 正方形面积16平方米,边长=? 或 长方形面积24平方米,长6米,宽=?
        """
        if random.choice([True, False]):
            # 正方形
            side = random.randint(5, 20)
            area = side * side
            content = f"正方形面积{area}平方米,边长"
            answer = f"{side}米"
        else:
            # 长方形
            length = random.randint(5, 20)
            width = random.randint(3, length - 1)
            area = length * width
            if random.choice([True, False]):
                content = f"长方形面积{area}平方米,长{length}米,宽"
                answer = f"{width}米"
            else:
                content = f"长方形面积{area}平方米,宽{width}米,长"
                answer = f"{length}米"

        return Question(
            index=0,
            content=content,
            answer=answer,
            difficulty="hard",
            operation_type="area_to_side"
        )

    def _generate_within_10000_add_sub(self, config: QuestionConfig) -> Question:
        """
        万以内的加减法
        例: 3456 + 2341 = 5797 或 7654 - 2345 = 5309
        """
        if random.choice([True, False]):
            # 加法
            num1 = random.randint(1000, 9999)
            num2 = random.randint(1000, 10000 - num1)
            answer = num1 + num2
            content = f"{num1} + {num2}"
        else:
            # 减法
            num1 = random.randint(1000, 9999)
            num2 = random.randint(1000, num1)
            answer = num1 - num2
            content = f"{num1} - {num2}"

        return Question(
            index=0,
            content=content,
            answer=str(answer),
            difficulty="hard",
            operation_type="within_10000_add_sub"
        )

    def _generate_one_digit_four_operations(self, config: QuestionConfig) -> Question:
        """
        一位数的四则运算
        例: 3 + 5 × 2 = 13
        """
        num1 = random.randint(1, 9)
        num2 = random.randint(1, 9)
        num3 = random.randint(1, 9)

        # 随机选择运算符组合
        ops = random.choice([
            ('+', '×'),
            ('+', '÷'),
            ('-', '×'),
            ('-', '÷')
        ])

        # 确保除法能整除
        if ops[1] == '÷':
            num3 = random.randint(1, 9)
            num2 = num3 * random.randint(1, 9)

        content = f"{num1} {ops[0]} {num2} {ops[1]} {num3}"

        # 计算答案(注意运算优先级)
        if ops[1] == '×':
            temp = num2 * num3
        else:  # ÷
            temp = num2 // num3

        if ops[0] == '+':
            answer = num1 + temp
        else:  # -
            answer = num1 - temp

        return Question(
            index=0,
            content=content,
            answer=str(answer),
            difficulty="hard",
            operation_type="one_digit_four_operations"
        )

    def _generate_one_digit_mul_hundreds(self, config: QuestionConfig) -> Question:
        """
        一位数乘整百数
        例: 5 × 300 = 1500
        """
        num1 = random.randint(1, 9)
        num2 = random.randint(1, 9) * 100
        answer = num1 * num2

        return Question(
            index=0,
            content=f"{num1} × {num2}",
            answer=str(answer),
            difficulty="easy",
            operation_type="one_digit_mul_hundreds"
        )

    def _generate_three_digit_with_0_mul_one(self, config: QuestionConfig) -> Question:
        """
        中间有0的三位数乘以一位数
        例: 305 × 4 = 1220
        """
        # 生成中间有0的三位数
        hundreds = random.randint(1, 9)
        ones = random.randint(1, 9)
        num1 = hundreds * 100 + ones

        num2 = random.randint(1, 9)
        answer = num1 * num2

        return Question(
            index=0,
            content=f"{num1} × {num2}",
            answer=str(answer),
            difficulty="medium",
            operation_type="three_digit_with_0_mul_one"
        )

    def _generate_three_digit_tail0_mul_one(self, config: QuestionConfig) -> Question:
        """
        末尾是0的三位数乘一位数
        例: 230 × 4 = 920
        """
        num1 = random.randint(10, 99) * 10
        num2 = random.randint(1, 9)
        answer = num1 * num2

        return Question(
            index=0,
            content=f"{num1} × {num2}",
            answer=str(answer),
            difficulty="medium",
            operation_type="three_digit_tail0_mul_one"
        )

    def _generate_two_digit_continuous_mul_one(self, config: QuestionConfig) -> Question:
        """
        两位数连续乘一位数
        例: 12 × 3 × 2 = 72
        """
        num1 = random.randint(10, 20)
        num2 = random.randint(2, 5)
        num3 = random.randint(2, 5)
        answer = num1 * num2 * num3

        return Question(
            index=0,
            content=f"{num1} × {num2} × {num3}",
            answer=str(answer),
            difficulty="medium",
            operation_type="two_digit_continuous_mul_one"
        )

    def _generate_two_digit_div_one_exact(self, config: QuestionConfig) -> Question:
        """
        两位数除以一位数(首位能整除)
        例: 48 ÷ 4 = 12
        """
        divisor = random.randint(2, 9)
        # 首位数字必须能被除数整除
        first_digit = random.choice([d for d in range(1, 10) if d % divisor == 0 or d >= divisor])
        second_digit = random.randint(0, 9)
        dividend = first_digit * 10 + second_digit

        # 确保能整除
        while dividend % divisor != 0:
            second_digit = random.randint(0, 9)
            dividend = first_digit * 10 + second_digit

        quotient = dividend // divisor

        return Question(
            index=0,
            content=f"{dividend} ÷ {divisor}",
            answer=str(quotient),
            difficulty="medium",
            operation_type="two_digit_div_one_exact"
        )

    def _generate_two_digit_div_one_remainder(self, config: QuestionConfig) -> Question:
        """
        两位数除以一位数(有余数)
        例: 47 ÷ 4 = 11...3
        """
        divisor = random.randint(2, 9)
        quotient = random.randint(1, 9)
        remainder = random.randint(1, divisor - 1)
        dividend = divisor * quotient + remainder

        return Question(
            index=0,
            content=f"{dividend} ÷ {divisor}",
            answer=f"{quotient}...{remainder}",
            difficulty="medium",
            operation_type="two_digit_div_one_remainder"
        )

    def _generate_hundreds_continuous_div(self, config: QuestionConfig) -> Question:
        """
        整百数连续除以一位数
        例: 800 ÷ 4 ÷ 2 = 100
        """
        num3 = random.randint(2, 5)
        num2 = random.randint(2, 5)
        quotient = random.randint(10, 99)
        num1 = quotient * num2 * num3

        answer = num1 // num2 // num3

        return Question(
            index=0,
            content=f"{num1} ÷ {num2} ÷ {num3}",
            answer=str(answer),
            difficulty="hard",
            operation_type="hundreds_continuous_div"
        )

    def _generate_three_digit_div_with_0(self, config: QuestionConfig) -> Question:
        """
        一位数除三位数(商中间有0)
        例: 408 ÷ 4 = 102
        """
        divisor = random.randint(2, 9)
        # 生成商中间有0的数,如102, 203等
        hundreds = random.randint(1, 9)
        ones = random.randint(1, 9)
        quotient = hundreds * 100 + ones
        dividend = divisor * quotient

        return Question(
            index=0,
            content=f"{dividend} ÷ {divisor}",
            answer=str(quotient),
            difficulty="hard",
            operation_type="three_digit_div_with_0"
        )

    def _generate_two_digit_continuous_sub(self, config: QuestionConfig) -> Question:
        """
        百以内两位数连减两位数
        例: 80 - 25 - 13 = 42
        """
        num1 = random.randint(50, 99)
        num2 = random.randint(10, num1 - 20)
        num3 = random.randint(10, num1 - num2 - 1)
        answer = num1 - num2 - num3

        return Question(
            index=0,
            content=f"{num1} - {num2} - {num3}",
            answer=str(answer),
            difficulty="medium",
            operation_type="two_digit_continuous_sub"
        )

    def _generate_within_1000_compare(self, config: QuestionConfig) -> Question:
        """
        千以内的数字比较
        例: 567 ○ 489 (填>、<或=)
        """
        num1 = random.randint(100, 999)
        num2 = random.randint(100, 999)

        if num1 > num2:
            answer = ">"
        elif num1 < num2:
            answer = "<"
        else:
            answer = "="

        return Question(
            index=0,
            content=f"{num1} ○ {num2}",
            answer=answer,
            difficulty="easy",
            operation_type="within_1000_compare"
        )

    def _generate_weight_unit_conversion(self, config: QuestionConfig) -> Question:
        """
        重量单位的换算
        例: 3千克=?克 或 5000克=?千克
        """
        if random.choice([True, False]):
            # 千克转克
            kg = random.randint(1, 10)
            g = kg * 1000
            content = f"{kg}千克"
            answer = f"{g}克"
        else:
            # 克转千克
            kg = random.randint(1, 10)
            g = kg * 1000
            content = f"{g}克"
            answer = f"{kg}千克"

        return Question(
            index=0,
            content=content,
            answer=answer,
            difficulty="easy",
            operation_type="weight_unit_conversion"
        )

    def _generate_time_calculation(self, config: QuestionConfig) -> Question:
        """
        简单时间的换算
        例: 2小时=?分 或 120分=?小时
        """
        if random.choice([True, False]):
            # 小时转分钟
            hours = random.randint(1, 5)
            minutes = hours * 60
            content = f"{hours}小时"
            answer = f"{minutes}分"
        else:
            # 分钟转小时
            hours = random.randint(1, 5)
            minutes = hours * 60
            content = f"{minutes}分"
            answer = f"{hours}小时"

        return Question(
            index=0,
            content=content,
            answer=answer,
            difficulty="easy",
            operation_type="time_calculation"
        )

    def _generate_operations_compare(self, config: QuestionConfig) -> Question:
        """
        百以内的加减乘除法大小比较
        例: 25 + 13 ○ 50 - 8
        """
        # 生成左侧运算
        left_num1 = random.randint(10, 50)
        left_num2 = random.randint(10, 50)
        left_op = random.choice(['+', '-', '×', '÷'])

        if left_op == '+':
            left_result = left_num1 + left_num2
        elif left_op == '-':
            left_result = abs(left_num1 - left_num2)
        elif left_op == '×':
            left_num1 = random.randint(2, 9)
            left_num2 = random.randint(2, 9)
            left_result = left_num1 * left_num2
        else:  # ÷
            left_num2 = random.randint(2, 9)
            left_num1 = left_num2 * random.randint(2, 9)
            left_result = left_num1 // left_num2

        # 生成右侧运算
        right_num1 = random.randint(10, 50)
        right_num2 = random.randint(10, 50)
        right_op = random.choice(['+', '-', '×', '÷'])

        if right_op == '+':
            right_result = right_num1 + right_num2
        elif right_op == '-':
            right_result = abs(right_num1 - right_num2)
        elif right_op == '×':
            right_num1 = random.randint(2, 9)
            right_num2 = random.randint(2, 9)
            right_result = right_num1 * right_num2
        else:  # ÷
            right_num2 = random.randint(2, 9)
            right_num1 = right_num2 * random.randint(2, 9)
            right_result = right_num1 // right_num2

        if left_result > right_result:
            answer = ">"
        elif left_result < right_result:
            answer = "<"
        else:
            answer = "="

        return Question(
            index=0,
            content=f"{left_num1} {left_op} {left_num2} ○ {right_num1} {right_op} {right_num2}",
            answer=answer,
            difficulty="hard",
            operation_type="operations_compare"
        )

    # ===== 四年级专项练习 =====
    def _generate_decimal_add_sub_1(self, config: QuestionConfig) -> Question:
        """
        小数的加法和减法(一)
        例: 4.31 + 7.08 = 11.39 或 9.82 - 2.65 = 7.17
        """
        if random.choice([True, False]):
            # 加法
            num1 = round(random.uniform(1, 10), 2)
            num2 = round(random.uniform(1, 10), 2)
            answer = round(num1 + num2, 2)
            content = f"{num1} + {num2}"
        else:
            # 减法
            num1 = round(random.uniform(5, 15), 2)
            num2 = round(random.uniform(1, num1), 2)
            answer = round(num1 - num2, 2)
            content = f"{num1} - {num2}"

        return Question(
            index=0,
            content=content,
            answer=str(answer),
            difficulty="medium",
            operation_type="decimal_add_sub_1"
        )

    def _generate_decimal_add_sub_2(self, config: QuestionConfig) -> Question:
        """
        小数的加法和减法(二)
        例: 70.06 + 44.94 = 115.00 或 31.45 - 19.45 = 12.00
        """
        if random.choice([True, False]):
            # 加法
            num1 = round(random.uniform(20, 100), 2)
            num2 = round(random.uniform(20, 100), 2)
            answer = round(num1 + num2, 2)
            content = f"{num1} + {num2}"
        else:
            # 减法
            num1 = round(random.uniform(30, 100), 2)
            num2 = round(random.uniform(10, num1), 2)
            answer = round(num1 - num2, 2)
            content = f"{num1} - {num2}"

        return Question(
            index=0,
            content=content,
            answer=str(answer),
            difficulty="medium",
            operation_type="decimal_add_sub_2"
        )

    def _generate_decimal_rounding(self, config: QuestionConfig) -> Question:
        """
        小数的保留
        例: 21.374(保留二位小数) = 21.37
        """
        num = round(random.uniform(10, 100), 3)
        decimal_places = random.choice([1, 2])

        if decimal_places == 1:
            answer = round(num, 1)
            content = f"{num}(保留一位小数)"
        else:
            answer = round(num, 2)
            content = f"{num}(保留二位小数)"

        return Question(
            index=0,
            content=content,
            answer=str(answer),
            difficulty="medium",
            operation_type="decimal_rounding"
        )

    def _generate_two_digit_mul_one(self, config: QuestionConfig) -> Question:
        """
        两位数乘一位数
        例: 71 × 8 = 568
        """
        num1 = random.randint(10, 99)
        num2 = random.randint(1, 9)
        answer = num1 * num2

        return Question(
            index=0,
            content=f"{num1} × {num2}",
            answer=str(answer),
            difficulty="medium",
            operation_type="two_digit_mul_one"
        )

    def _generate_hundreds_tens_mul_one(self, config: QuestionConfig) -> Question:
        """
        几百几十数乘一位数
        例: 600 × 2 = 1200 或 80 × 9 = 720
        """
        if random.choice([True, False]):
            # 整百数
            num1 = random.randint(1, 9) * 100
        else:
            # 整十数
            num1 = random.randint(1, 9) * 10

        num2 = random.randint(1, 9)
        answer = num1 * num2

        return Question(
            index=0,
            content=f"{num1} × {num2}",
            answer=str(answer),
            difficulty="easy",
            operation_type="hundreds_tens_mul_one"
        )

    def _generate_two_digit_mul_three_digit(self, config: QuestionConfig) -> Question:
        """
        两位数乘三位数
        例: 26 × 351 = 9126
        """
        num1 = random.randint(10, 99)
        num2 = random.randint(100, 999)
        answer = num1 * num2

        return Question(
            index=0,
            content=f"{num1} × {num2}",
            answer=str(answer),
            difficulty="hard",
            operation_type="two_digit_mul_three_digit"
        )

    def _generate_tens_div_tens(self, config: QuestionConfig) -> Question:
        """
        整十数除整十数
        例: 80 ÷ 40 = 2
        """
        divisor = random.randint(2, 9) * 10
        quotient = random.randint(1, 9)
        dividend = divisor * quotient

        return Question(
            index=0,
            content=f"{dividend} ÷ {divisor}",
            answer=str(quotient),
            difficulty="easy",
            operation_type="tens_div_tens"
        )

    def _generate_three_digit_div_tens(self, config: QuestionConfig) -> Question:
        """
        三位数除整十数
        例: 560 ÷ 80 = 7
        """
        divisor = random.randint(2, 9) * 10
        quotient = random.randint(2, 99)
        dividend = divisor * quotient

        return Question(
            index=0,
            content=f"{dividend} ÷ {divisor}",
            answer=str(quotient),
            difficulty="medium",
            operation_type="three_digit_div_tens"
        )

    def _generate_three_digit_div_two_digit_g4(self, config: QuestionConfig) -> Question:
        """
        三位数除两位数
        例: 948 ÷ 12 = 79
        """
        divisor = random.randint(11, 99)
        quotient = random.randint(2, 99)
        dividend = divisor * quotient

        return Question(
            index=0,
            content=f"{dividend} ÷ {divisor}",
            answer=str(quotient),
            difficulty="hard",
            operation_type="three_digit_div_two_digit_g4"
        )

    def _generate_three_digit_div_two_digit_g4_2(self, config: QuestionConfig) -> Question:
        """
        三位数除两位数(另一个版本)
        例: 810 ÷ 30 = 27
        """
        divisor = random.randint(10, 90)
        if divisor % 10 != 0:
            divisor = (divisor // 10) * 10
        quotient = random.randint(2, 99)
        dividend = divisor * quotient

        return Question(
            index=0,
            content=f"{dividend} ÷ {divisor}",
            answer=str(quotient),
            difficulty="medium",
            operation_type="three_digit_div_two_digit_g4_2"
        )

    def _generate_tens_div_hundreds_tens(self, config: QuestionConfig) -> Question:
        """
        整十数除几百几十数
        例: 810 ÷ 10 = 81
        """
        divisor = random.randint(1, 9) * 10
        quotient = random.randint(10, 99)
        dividend = divisor * quotient

        return Question(
            index=0,
            content=f"{dividend} ÷ {divisor}",
            answer=str(quotient),
            difficulty="easy",
            operation_type="tens_div_hundreds_tens"
        )

    def _generate_two_digit_four_operations(self, config: QuestionConfig) -> Question:
        """
        两位数的四则运算
        例: 24 × 19 - 34 = 422
        例: 96 ÷ 32 × 67 = 201
        """
        ops = random.choice([
            ('×', '-'),
            ('×', '+'),
            ('÷', '×'),
            ('÷', '+')
        ])

        if ops[0] == '×':
            num1 = random.randint(10, 30)
            num2 = random.randint(10, 30)
            temp = num1 * num2
        else:  # ÷
            num2 = random.randint(2, 9)
            num1 = num2 * random.randint(10, 30)
            temp = num1 // num2

        if ops[1] == '+':
            num3 = random.randint(10, 99)
            answer = temp + num3
        elif ops[1] == '-':
            num3 = random.randint(10, min(99, temp))
            answer = temp - num3
        else:  # ×
            num3 = random.randint(2, 20)
            answer = temp * num3

        return Question(
            index=0,
            content=f"{num1} {ops[0]} {num2} {ops[1]} {num3}",
            answer=str(answer),
            difficulty="hard",
            operation_type="two_digit_four_operations"
        )

    def _generate_within_1000_four_operations(self, config: QuestionConfig) -> Question:
        """
        千以内的四则运算
        例: 826 - 196 ÷ 7 = 798
        例: 96 ÷ 32 × 67 = 201
        """
        ops = random.choice([
            ('-', '÷'),
            ('+', '÷'),
            ('÷', '×'),
        ])

        if ops[1] == '÷':
            num3 = random.randint(2, 9)
            num2 = num3 * random.randint(10, 50)
            temp = num2 // num3
        else:  # ×
            num2 = random.randint(2, 20)
            num3 = random.randint(2, 20)
            temp = num2 * num3

        if ops[0] == '+':
            num1 = random.randint(100, 800)
            answer = num1 + temp
        elif ops[0] == '-':
            num1 = random.randint(temp + 100, 999)
            answer = num1 - temp
        else:  # ÷
            num3 = random.randint(2, 9)
            num1 = num3 * random.randint(10, 30)
            temp = num1 // num3
            num2 = random.randint(2, 20)
            answer = temp * num2

        return Question(
            index=0,
            content=f"{num1} {ops[0]} {num2} {ops[1]} {num3}",
            answer=str(answer),
            difficulty="hard",
            operation_type="within_1000_four_operations"
        )

    def _generate_within_1000_bracket_operations(self, config: QuestionConfig) -> Question:
        """
        千以内含括号的四则运算
        例: 8 × (910 - 869) = 328
        例: (902 - 526) ÷ 8 = 47
        """
        ops = random.choice([
            ('×', '(', '-', ')'),
            ('×', '(', '+', ')'),
            ('(', '-', ')', '÷'),
            ('(', '+', ')', '÷')
        ])

        if ops[0] == '×':
            # 外部乘法
            num1 = random.randint(2, 9)
            if ops[2] == '-':
                num3 = random.randint(100, 500)
                num2 = random.randint(num3 + 1, 900)
                bracket_result = num2 - num3
            else:  # +
                num2 = random.randint(100, 500)
                num3 = random.randint(100, 500)
                bracket_result = num2 + num3
            answer = num1 * bracket_result
            content = f"{num1} × ({num2} {ops[2]} {num3})"
        else:  # 外部除法
            if ops[1] == '-':
                num2 = random.randint(500, 900)
                num1 = random.randint(100, num2 - 100)
                bracket_result = num2 - num1
            else:  # +
                num1 = random.randint(100, 500)
                num2 = random.randint(100, 500)
                bracket_result = num1 + num2

            # 确保能整除
            num3 = random.randint(2, 9)
            bracket_result = (bracket_result // num3) * num3
            # 重新计算
            if ops[1] == '-':
                num1 = num2 - bracket_result
            else:
                num2 = bracket_result - num1

            answer = bracket_result // num3
            content = f"({num1} {ops[1]} {num2}) ÷ {num3}"

        return Question(
            index=0,
            content=content,
            answer=str(answer),
            difficulty="hard",
            operation_type="within_1000_bracket_operations"
        )

    def _generate_within_1000_round_add(self, config: QuestionConfig) -> Question:
        """
        千以内的凑整加法巧算
        例: 291 + 144 + 209 = 644 (291+209=500, 500+144=644)
        """
        # 生成两个能凑整的数
        target = random.randint(2, 9) * 100
        num1 = random.randint(100, target - 100)
        num3 = target - num1
        num2 = random.randint(100, 500)

        answer = num1 + num2 + num3

        return Question(
            index=0,
            content=f"{num1} + {num2} + {num3}",
            answer=str(answer),
            difficulty="medium",
            operation_type="within_1000_round_add"
        )

    def _generate_add_commutative_associative_1(self, config: QuestionConfig) -> Question:
        """
        应用加法交换律和结合律简便计算1
        例: 184 + 316 + 178 = 678 (184+316=500, 500+178=678)
        """
        # 生成两个能凑整的数
        target = random.randint(3, 9) * 100
        num1 = random.randint(100, target - 100)
        num2 = target - num1
        num3 = random.randint(100, 500)

        answer = num1 + num2 + num3

        return Question(
            index=0,
            content=f"{num1} + {num2} + {num3}",
            answer=str(answer),
            difficulty="medium",
            operation_type="add_commutative_associative_1"
        )

    def _generate_add_commutative_associative_2(self, config: QuestionConfig) -> Question:
        """
        应用加法交换律和结合律简便计算2
        例: 166 + (188 + 234) = 588 或 139 + 161 + 364 + 36 = 700
        """
        if random.choice([True, False]):
            # 三个数,带括号
            target = random.randint(3, 9) * 100
            num2 = random.randint(100, target - 100)
            num3 = target - num2
            num1 = random.randint(100, 500)
            answer = num1 + num2 + num3
            content = f"{num1} + ({num2} + {num3})"
        else:
            # 四个数
            target1 = random.randint(2, 5) * 100
            target2 = random.randint(3, 6) * 100
            num1 = random.randint(100, target1 - 100)
            num2 = target1 - num1
            num3 = random.randint(100, target2 - 100)
            num4 = target2 - num3
            answer = num1 + num2 + num3 + num4
            content = f"{num1} + {num2} + {num3} + {num4}"

        return Question(
            index=0,
            content=content,
            answer=str(answer),
            difficulty="medium",
            operation_type="add_commutative_associative_2"
        )

    def _generate_operation_laws(self, config: QuestionConfig) -> Question:
        """
        运用运算律巧算的算法
        例: 19 × 25 × 2 = 950 (25×2=50, 19×50=950)
        """
        # 选择巧算类型
        calc_type = random.choice(['25×4', '25×2', '125×8'])

        if calc_type == '25×4':
            num1 = random.randint(10, 50)
            content = f"{num1} × 25 × 4"
            answer = num1 * 25 * 4
        elif calc_type == '25×2':
            num1 = random.randint(10, 50)
            content = f"{num1} × 25 × 2"
            answer = num1 * 25 * 2
        else:  # 125×8
            num1 = random.randint(5, 30)
            content = f"{num1} × 125 × 8"
            answer = num1 * 125 * 8

        return Question(
            index=0,
            content=content,
            answer=str(answer),
            difficulty="hard",
            operation_type="operation_laws"
        )

    def _generate_mul_distributive_1(self, config: QuestionConfig) -> Question:
        """
        巧用乘法分配律(一)
        例: 77 × 74 - 27 × 74 = 3700 ((77-27)×74=50×74=3700)
        例: 73 × 19 + 73 = 1460 (73×19+73×1=73×20=1460)
        """
        if random.choice([True, False]):
            # a×c - b×c 类型
            c = random.randint(10, 99)
            a = random.randint(50, 99)
            b = random.randint(10, a - 10)
            answer = (a - b) * c
            content = f"{a} × {c} - {b} × {c}"
        else:
            # a×b + a 类型
            a = random.randint(10, 99)
            b = random.randint(10, 30)
            answer = a * (b + 1)
            content = f"{a} × {b} + {a}"

        return Question(
            index=0,
            content=content,
            answer=str(answer),
            difficulty="hard",
            operation_type="mul_distributive_1"
        )

    def _generate_mul_distributive_2(self, config: QuestionConfig) -> Question:
        """
        巧用乘法分配律(二)
        例: 579 ÷ 7 - 159 ÷ 7 = 60 ((579-159)÷7=420÷7=60)
        例: 125 ÷ 8 + 435 ÷ 8 = 70 ((125+435)÷8=560÷8=70)
        """
        c = random.randint(5, 9)

        if random.choice([True, False]):
            # a÷c - b÷c 类型
            result = random.randint(30, 90)
            temp = result * c
            a_part = random.randint(50, temp - 50)
            b_part = temp - a_part
            a = c * random.randint(10, 99) + a_part
            b = c * random.randint(10, 50) + b_part
            answer = (a - b) // c
            content = f"{a} ÷ {c} - {b} ÷ {c}"
        else:
            # a÷c + b÷c 类型
            result = random.randint(50, 100)
            a = c * random.randint(10, result // 2)
            b = c * result - a
            answer = (a + b) // c
            content = f"{a} ÷ {c} + {b} ÷ {c}"

        return Question(
            index=0,
            content=content,
            answer=str(answer),
            difficulty="hard",
            operation_type="mul_distributive_2"
        )

    def _generate_approximate_wan_yi(self, config: QuestionConfig) -> Question:
        """
        以万和亿做单位的近似数认识
        例: 129000 ≈ 13万 或 650000000 ≈ 7亿
        """
        if random.choice([True, False]):
            # 万
            num = random.randint(10000, 999999)
            wan = round(num / 10000)
            content = f"{num} ≈ ?万"
            answer = f"{wan}万"
        else:
            # 亿
            num = random.randint(100000000, 9999999999)
            yi = round(num / 100000000)
            content = f"{num} ≈ ?亿"
            answer = f"{yi}亿"

        return Question(
            index=0,
            content=content,
            answer=answer,
            difficulty="medium",
            operation_type="approximate_wan_yi"
        )

    def _generate_compare_within_1000_expressions(self, config: QuestionConfig) -> Question:
        """
        比较千以内的算式大小比较
        例: 71 × 85 + 211 ○ 71 × (85 + 211)
        """
        a = random.randint(10, 99)
        b = random.randint(10, 99)
        c = random.randint(100, 500)

        # 左侧: a×b+c
        left = a * b + c
        # 右侧: a×(b+c)
        right = a * (b + c)

        if left > right:
            answer = ">"
        elif left < right:
            answer = "<"
        else:
            answer = "="

        return Question(
            index=0,
            content=f"{a} × {b} + {c} ○ {a} × ({b} + {c})",
            answer=answer,
            difficulty="hard",
            operation_type="compare_within_1000_expressions"
        )

    # ===== 五年级专项练习 =====
    def _generate_decimal_mul_within10(self, config: QuestionConfig) -> Question:
        """
        10以内小数乘法
        例: 8.3 × 2.9 = 24.07
        """
        num1 = round(random.uniform(1, 10), 1)
        num2 = round(random.uniform(1, 10), 1)
        answer = round(num1 * num2, 2)

        return Question(
            index=0,
            content=f"{num1} × {num2}",
            answer=str(answer),
            difficulty="hard",
            operation_type="decimal_mul_within10"
        )

    def _generate_decimal_mul_tens_hundreds(self, config: QuestionConfig) -> Question:
        """
        10以内小数乘整十整百数
        例: 6.8 × 20 = 136 或 0.2 × 500 = 100
        """
        num1 = round(random.uniform(0.1, 10), 1)
        if random.choice([True, False]):
            # 整十数
            num2 = random.randint(1, 9) * 10
        else:
            # 整百数
            num2 = random.randint(1, 9) * 100
        answer = round(num1 * num2, 2)

        return Question(
            index=0,
            content=f"{num1} × {num2}",
            answer=str(answer),
            difficulty="medium",
            operation_type="decimal_mul_tens_hundreds"
        )

    def _generate_decimal_mul_div_mixed(self, config: QuestionConfig) -> Question:
        """
        10以内小数乘法除法混运算
        例: 7.46 × 9.83 = 73.31 或 1.46 ÷ 0.2 = 7.3
        """
        if random.choice([True, False]):
            # 乘法
            num1 = round(random.uniform(1, 10), 2)
            num2 = round(random.uniform(1, 10), 2)
            answer = round(num1 * num2, 2)
            content = f"{num1} × {num2}"
        else:
            # 除法
            num2 = round(random.uniform(0.1, 1), 1)
            num1 = round(random.uniform(1, 10), 2)
            answer = round(num1 / num2, 2)
            content = f"{num1} ÷ {num2}"

        return Question(
            index=0,
            content=content,
            answer=str(answer),
            difficulty="hard",
            operation_type="decimal_mul_div_mixed"
        )

    def _generate_decimal_mul_integer(self, config: QuestionConfig) -> Question:
        """
        10以内小数乘整数
        例: 7.46 × 8 = 59.68
        """
        num1 = round(random.uniform(1, 10), 2)
        num2 = random.randint(2, 9)
        answer = round(num1 * num2, 2)

        return Question(
            index=0,
            content=f"{num1} × {num2}",
            answer=str(answer),
            difficulty="medium",
            operation_type="decimal_mul_integer"
        )

    def _generate_decimal_add_sub_mul_mixed(self, config: QuestionConfig) -> Question:
        """
        10以内小数加减乘混运算
        例: 7.7 - 6.7 × 0.7 = 3.01 或 9.1 + 1 - 3.2 = 6.9
        """
        ops = random.choice([
            ('-', '×'),
            ('+', '-')
        ])

        if ops == ('-', '×'):
            # a - b × c
            num1 = round(random.uniform(5, 10), 1)
            num2 = round(random.uniform(1, 9), 1)
            num3 = round(random.uniform(0.1, 1), 1)
            # 注意运算优先级: 先乘后减
            answer = round(num1 - num2 * num3, 2)
            content = f"{num1} - {num2} × {num3}"
        else:
            # a + b - c
            num1 = round(random.uniform(5, 10), 1)
            num2 = round(random.uniform(1, 5), 1)
            num3 = round(random.uniform(1, 5), 1)
            answer = round(num1 + num2 - num3, 2)
            content = f"{num1} + {num2} - {num3}"

        return Question(
            index=0,
            content=content,
            answer=str(answer),
            difficulty="hard",
            operation_type="decimal_add_sub_mul_mixed"
        )

    def _generate_decimal_div_round_int(self, config: QuestionConfig) -> Question:
        """
        10以内小数除法,商保留整数
        例: 1.09 ÷ 0.2 ≈ 5
        """
        num2 = round(random.uniform(0.1, 1), 1)
        num1 = round(random.uniform(1, 10), 2)
        answer = int(round(num1 / num2))

        return Question(
            index=0,
            content=f"{num1} ÷ {num2} ≈",
            answer=str(answer),
            difficulty="medium",
            operation_type="decimal_div_round_int"
        )

    def _generate_decimal_div_round_1(self, config: QuestionConfig) -> Question:
        """
        20以内小数除法,商保留一位小数
        例: 9.09 ÷ 0.2 ≈ 45.5
        """
        num2 = round(random.uniform(0.1, 1), 1)
        num1 = round(random.uniform(1, 20), 2)
        answer = round(num1 / num2, 1)

        return Question(
            index=0,
            content=f"{num1} ÷ {num2} ≈",
            answer=str(answer),
            difficulty="medium",
            operation_type="decimal_div_round_1"
        )

    def _generate_decimal_div_round_2(self, config: QuestionConfig) -> Question:
        """
        20以内小数除法,商保留两位小数
        例: 14.15 ÷ 0.4 ≈ 35.38
        """
        num2 = round(random.uniform(0.1, 1), 1)
        num1 = round(random.uniform(1, 20), 2)
        answer = round(num1 / num2, 2)

        return Question(
            index=0,
            content=f"{num1} ÷ {num2} ≈",
            answer=str(answer),
            difficulty="medium",
            operation_type="decimal_div_round_2"
        )

    def _generate_decimal_div_round_int_20(self, config: QuestionConfig) -> Question:
        """
        20以内小数除法,商保留整数
        例: 17.31 ÷ 0.4 ≈ 43
        """
        num2 = round(random.uniform(0.1, 1), 1)
        num1 = round(random.uniform(1, 20), 2)
        answer = int(round(num1 / num2))

        return Question(
            index=0,
            content=f"{num1} ÷ {num2} ≈",
            answer=str(answer),
            difficulty="medium",
            operation_type="decimal_div_round_int_20"
        )

    def _generate_parallelogram_area(self, config: QuestionConfig) -> Question:
        """
        平行四边形面积计算
        例: 边长17cm,高63cm,面积=1071cm²
        """
        side = random.randint(10, 50)
        height = random.randint(10, 100)
        area = side * height

        return Question(
            index=0,
            content=f"平行四边形的边长是{side}cm,高是{height}cm,面积",
            answer=f"{area}cm²",
            difficulty="easy",
            operation_type="parallelogram_area"
        )

    def _generate_parallelogram_height(self, config: QuestionConfig) -> Question:
        """
        已知边长和面积求高
        例: 边长91cm,面积5642cm²,高=62cm
        """
        side = random.randint(10, 100)
        height = random.randint(10, 100)
        area = side * height

        return Question(
            index=0,
            content=f"平行四边形的边长是{side}cm,面积是{area}cm²,高",
            answer=f"{height}cm",
            difficulty="medium",
            operation_type="parallelogram_height"
        )

    def _generate_parallelogram_side(self, config: QuestionConfig) -> Question:
        """
        已知面积和高求边长
        例: 面积1170cm²,高18cm,边长=65cm
        """
        side = random.randint(10, 100)
        height = random.randint(10, 100)
        area = side * height

        return Question(
            index=0,
            content=f"平行四边形的面积是{area}cm²,高是{height}cm,边长",
            answer=f"{side}cm",
            difficulty="medium",
            operation_type="parallelogram_side"
        )

    def _generate_triangle_area(self, config: QuestionConfig) -> Question:
        """
        三角形面积计算
        例: 底39cm,高42cm,面积=819cm²
        """
        base = random.randint(10, 100)
        height = random.randint(10, 100)
        area = base * height // 2

        return Question(
            index=0,
            content=f"三角形的底边是{base}cm,高是{height}cm,面积",
            answer=f"{area}cm²",
            difficulty="easy",
            operation_type="triangle_area"
        )

    def _generate_triangle_height(self, config: QuestionConfig) -> Question:
        """
        已知面积和底求高
        例: 底34cm,面积663cm²,高=39cm
        """
        base = random.randint(10, 100)
        height = random.randint(10, 100)
        area = base * height // 2

        return Question(
            index=0,
            content=f"三角形的底边是{base}cm,面积是{area}cm²,高",
            answer=f"{height}cm",
            difficulty="medium",
            operation_type="triangle_height"
        )

    def _generate_triangle_base(self, config: QuestionConfig) -> Question:
        """
        已知面积和高求底
        例: 面积198cm²,高33cm,底=12cm
        """
        base = random.randint(10, 100)
        height = random.randint(10, 100)
        area = base * height // 2

        return Question(
            index=0,
            content=f"三角形的面积是{area}cm²,高是{height}cm,底长",
            answer=f"{base}cm",
            difficulty="medium",
            operation_type="triangle_base"
        )

    def _generate_trapezoid_area(self, config: QuestionConfig) -> Question:
        """
        梯形面积计算
        例: 上底31cm,下底38cm,高23cm,面积=793.5cm²
        """
        top = random.randint(10, 50)
        bottom = random.randint(top + 5, 80)
        height = random.randint(10, 50)
        area = (top + bottom) * height / 2

        return Question(
            index=0,
            content=f"梯形的上底是{top}cm,下底是{bottom}cm,高是{height}cm,面积",
            answer=f"{area}cm²",
            difficulty="medium",
            operation_type="trapezoid_area"
        )

    def _generate_trapezoid_height(self, config: QuestionConfig) -> Question:
        """
        已知上下底之和和面积求高
        例: 上下底之和22cm,面积121cm²,高=11cm
        """
        bases_sum = random.randint(20, 100)
        height = random.randint(10, 50)
        area = bases_sum * height / 2

        return Question(
            index=0,
            content=f"梯形的上下底之和是{bases_sum}cm,面积是{area}cm²,高",
            answer=f"{height}cm",
            difficulty="medium",
            operation_type="trapezoid_height"
        )

    def _generate_trapezoid_bases_sum(self, config: QuestionConfig) -> Question:
        """
        已知高和面积求上下底之和
        例: 高20cm,面积460cm²,上下底之和=46cm
        """
        bases_sum = random.randint(20, 100)
        height = random.randint(10, 50)
        area = bases_sum * height / 2

        return Question(
            index=0,
            content=f"梯形的高是{height}cm,面积是{area}cm²,上下底之和",
            answer=f"{bases_sum}cm",
            difficulty="medium",
            operation_type="trapezoid_bases_sum"
        )

    def _generate_pi_mul_one_digit(self, config: QuestionConfig) -> Question:
        """
        π乘一位整数
        例: 3.14 × 5 = 15.7
        """
        num = random.randint(1, 9)
        answer = round(3.14 * num, 2)

        return Question(
            index=0,
            content=f"3.14 × {num}",
            answer=str(answer),
            difficulty="easy",
            operation_type="pi_mul_one_digit"
        )

    def _generate_pi_mul_two_digit(self, config: QuestionConfig) -> Question:
        """
        π乘两位整数
        例: 3.14 × 92 = 288.88
        """
        num = random.randint(10, 99)
        answer = round(3.14 * num, 2)

        return Question(
            index=0,
            content=f"3.14 × {num}",
            answer=str(answer),
            difficulty="medium",
            operation_type="pi_mul_two_digit"
        )

    # ===== 六年级专项练习 =====

    def _generate_decimal_to_percent(self, config: QuestionConfig) -> Question:
        """
        小数转换百分数
        例: 0.44 = 44%
        """
        # 生成0.01到0.99的小数(保留两位)
        decimal_num = round(random.uniform(0.01, 0.99), 2)
        percent = int(decimal_num * 100)

        return Question(
            index=0,
            content=f"{decimal_num} = ？%",
            answer=f"{percent}%",
            difficulty="easy",
            operation_type="decimal_to_percent"
        )

    def _generate_percent_to_decimal(self, config: QuestionConfig) -> Question:
        """
        百分数转换小数
        例: 92% = 0.92
        """
        percent = random.randint(1, 99)
        decimal_num = round(percent / 100, 2)

        return Question(
            index=0,
            content=f"{percent}% = ？",
            answer=str(decimal_num),
            difficulty="easy",
            operation_type="percent_to_decimal"
        )

    def _generate_circle_perimeter(self, config: QuestionConfig) -> Question:
        """
        圆的周长(π=3.14)
        公式: C = 2πr
        例: 半径9cm,周长 = 2 × 3.14 × 9 = 56.52cm
        """
        radius = random.randint(1, 20)
        perimeter = round(2 * 3.14 * radius, 2)

        return Question(
            index=0,
            content=f"圆的半径为{radius}cm,周长",
            answer=f"{perimeter}cm",
            difficulty="medium",
            operation_type="circle_perimeter"
        )

    def _generate_circle_area(self, config: QuestionConfig) -> Question:
        """
        圆的面积(π=3.14)
        公式: S = πr²
        例: 半径9cm,面积 = 3.14 × 9² = 254.34cm²
        """
        radius = random.randint(1, 20)
        area = round(3.14 * radius * radius, 2)

        return Question(
            index=0,
            content=f"圆的半径为{radius}cm,面积",
            answer=f"{area}cm²",
            difficulty="medium",
            operation_type="circle_area"
        )

    def _generate_cylinder_volume(self, config: QuestionConfig) -> Question:
        """
        圆柱的体积
        公式: V = 底面积 × 高
        例: 底面积13cm²,高2cm,体积 = 13 × 2 = 26cm³
        """
        base_area = random.randint(5, 50)
        height = random.randint(2, 20)
        volume = base_area * height

        return Question(
            index=0,
            content=f"圆柱的底面积是{base_area}cm²,高是{height}cm,体积",
            answer=f"{volume}cm³",
            difficulty="easy",
            operation_type="cylinder_volume"
        )

    def _generate_cone_volume(self, config: QuestionConfig) -> Question:
        """
        圆锥的体积
        公式: V = 1/3 × 底面积 × 高
        例: 底面积9cm²,高9cm,体积 = 1/3 × 9 × 9 = 27cm³
        """
        base_area = random.randint(3, 30)
        height = random.randint(3, 30)
        # 确保结果是整数,选择能被3整除的值
        while (base_area * height) % 3 != 0:
            base_area = random.randint(3, 30)
            height = random.randint(3, 30)

        volume = (base_area * height) // 3

        return Question(
            index=0,
            content=f"圆锥的底面积是{base_area}cm²,高是{height}cm,体积",
            answer=f"{volume}cm³",
            difficulty="medium",
            operation_type="cone_volume"
        )

    # ===== 一年级补充专项练习 =====

    def _generate_semester1_comprehensive(self, config: QuestionConfig) -> Question:
        """
        第一册数学计算综合练习题
        例: 20 - 19 + 17 = 18 或 2 + 7 + 1 = 10
        """
        # 生成10-20以内的加减混合运算
        num1 = random.randint(10, 20)
        num2 = random.randint(1, num1)
        num3 = random.randint(1, 10)

        op1 = random.choice(['+', '-'])
        if op1 == '+':
            result = num1 + num2 + num3
            content = f"{num1} + {num2} + {num3}"
        else:
            result = num1 - num2 + num3
            content = f"{num1} - {num2} + {num3}"

        return Question(
            index=0,
            content=content,
            answer=str(result),
            difficulty="hard",
            operation_type="semester1_comprehensive"
        )

    def _generate_semester2_comprehensive(self, config: QuestionConfig) -> Question:
        """
        第二册数学计算综合练习题
        例: 39 - 21 = 18 或 20 + 26 = 46
        """
        # 100以内的加减法
        op = random.choice(['+', '-'])
        if op == '+':
            num1 = random.randint(10, 80)
            num2 = random.randint(10, 99 - num1)
            result = num1 + num2
            content = f"{num1} + {num2}"
        else:
            num1 = random.randint(20, 99)
            num2 = random.randint(10, num1 - 10)
            result = num1 - num2
            content = f"{num1} - {num2}"

        return Question(
            index=0,
            content=content,
            answer=str(result),
            difficulty="medium",
            operation_type="semester2_comprehensive"
        )

    def _generate_within100_fill_blank(self, config: QuestionConfig) -> Question:
        """
        100以内的填括号
        例: 19 + ? = 31 或 45 - ? = 23
        """
        blank_position = random.choice(['first', 'second', 'result'])
        operation = random.choice(['+', '-'])

        if operation == '+':
            num1 = random.randint(1, 90)
            num2 = random.randint(1, 99 - num1)
            result = num1 + num2

            if blank_position == 'first':
                content = f"( ) + {num2} = {result}"
                answer = str(num1)
            elif blank_position == 'second':
                content = f"{num1} + ( ) = {result}"
                answer = str(num2)
            else:
                content = f"{num1} + {num2} = ( )"
                answer = str(result)
        else:
            num1 = random.randint(10, 99)
            num2 = random.randint(1, num1)
            result = num1 - num2

            if blank_position == 'first':
                content = f"( ) - {num2} = {result}"
                answer = str(num1)
            elif blank_position == 'second':
                content = f"{num1} - ( ) = {result}"
                answer = str(num2)
            else:
                content = f"{num1} - {num2} = ( )"
                answer = str(result)

        return Question(
            index=0,
            content=content,
            answer=answer,
            difficulty="medium",
            operation_type="within100_fill_blank"
        )

    # 10以内连加连减
    def _generate_within10_continuous_add(self, config: QuestionConfig) -> Question:
        """
        10以内三个数连加
        例: 2 + 1 + 5 = 8
        """
        num1 = random.randint(1, 8)
        num2 = random.randint(1, 9 - num1)
        num3 = random.randint(1, 10 - num1 - num2)
        answer = num1 + num2 + num3

        return Question(
            index=0,
            content=f"{num1} + {num2} + {num3}",
            answer=str(answer),
            difficulty="medium",
            operation_type="within10_continuous_add"
        )

    def _generate_within10_continuous_subtract(self, config: QuestionConfig) -> Question:
        """
        10以内三个数连减
        例: 5 - 2 - 1 = 2
        """
        num1 = random.randint(3, 10)
        num2 = random.randint(1, num1 - 2)
        num3 = random.randint(1, num1 - num2)
        answer = num1 - num2 - num3

        return Question(
            index=0,
            content=f"{num1} - {num2} - {num3}",
            answer=str(answer),
            difficulty="medium",
            operation_type="within10_continuous_subtract"
        )

    def _generate_within10_continuous_mixed(self, config: QuestionConfig) -> Question:
        """
        10以内三个数连加连减混合
        例: 2 + 1 + 5 = 8 或 5 - 2 - 1 = 2
        """
        if random.choice([True, False]):
            return self._generate_within10_continuous_add(config)
        else:
            return self._generate_within10_continuous_subtract(config)

    def _generate_within10_add_sub_mixed(self, config: QuestionConfig) -> Question:
        """
        10以内的加减混合
        例: 5 - 0 + 1 = 6
        """
        num1 = random.randint(1, 10)
        num2 = random.randint(0, num1)
        temp = num1 - num2
        num3 = random.randint(0, 10 - temp)
        answer = temp + num3

        return Question(
            index=0,
            content=f"{num1} - {num2} + {num3}",
            answer=str(answer),
            difficulty="medium",
            operation_type="within10_add_sub_mixed"
        )

    # 20以内连加连减
    def _generate_within20_continuous_add(self, config: QuestionConfig) -> Question:
        """
        20以内三个数的加法
        例: 12 + 1 + 5 = 18
        """
        num1 = random.randint(1, 18)
        num2 = random.randint(1, 19 - num1)
        num3 = random.randint(1, 20 - num1 - num2)
        answer = num1 + num2 + num3

        return Question(
            index=0,
            content=f"{num1} + {num2} + {num3}",
            answer=str(answer),
            difficulty="medium",
            operation_type="within20_continuous_add"
        )

    def _generate_within20_continuous_subtract(self, config: QuestionConfig) -> Question:
        """
        20以内三个数的减法
        例: 15 - 4 - 7 = 4
        """
        num1 = random.randint(5, 20)
        num2 = random.randint(1, num1 - 3)
        num3 = random.randint(1, num1 - num2)
        answer = num1 - num2 - num3

        return Question(
            index=0,
            content=f"{num1} - {num2} - {num3}",
            answer=str(answer),
            difficulty="medium",
            operation_type="within20_continuous_subtract"
        )

    def _generate_within20_continuous_mixed(self, config: QuestionConfig) -> Question:
        """
        20以内三个数的加减法
        例: 15 - 4 - 7 = 4 或 12 + 1 + 5 = 18
        """
        if random.choice([True, False]):
            return self._generate_within20_continuous_add(config)
        else:
            return self._generate_within20_continuous_subtract(config)

    def _generate_within20_add_sub_mixed(self, config: QuestionConfig) -> Question:
        """
        20以内的加减混合
        例: 19 - 3 + 0 = 16
        """
        num1 = random.randint(5, 20)
        num2 = random.randint(0, num1)
        temp = num1 - num2
        num3 = random.randint(0, 20 - temp)
        answer = temp + num3

        return Question(
            index=0,
            content=f"{num1} - {num2} + {num3}",
            answer=str(answer),
            difficulty="medium",
            operation_type="within20_add_sub_mixed"
        )

    # 100以内连加连减
    def _generate_within100_continuous_add(self, config: QuestionConfig) -> Question:
        """
        和在100以内的连加
        例: 7 + 67 + 18 = 92
        """
        num1 = random.randint(1, 90)
        num2 = random.randint(1, 99 - num1)
        num3 = random.randint(1, 100 - num1 - num2)
        answer = num1 + num2 + num3

        return Question(
            index=0,
            content=f"{num1} + {num2} + {num3}",
            answer=str(answer),
            difficulty="hard",
            operation_type="within100_continuous_add"
        )

    def _generate_within100_continuous_subtract(self, config: QuestionConfig) -> Question:
        """
        被减数在100以内的连减
        例: 76 - 49 - 11 = 16
        """
        num1 = random.randint(20, 99)
        num2 = random.randint(10, num1 - 10)
        num3 = random.randint(1, num1 - num2)
        answer = num1 - num2 - num3

        return Question(
            index=0,
            content=f"{num1} - {num2} - {num3}",
            answer=str(answer),
            difficulty="hard",
            operation_type="within100_continuous_subtract"
        )

    def _generate_within100_continuous_mixed(self, config: QuestionConfig) -> Question:
        """
        100以内连加连减混合运算
        例: 45 + 32 + 13 = 90 或 37 - 10 - 9 = 18
        """
        if random.choice([True, False]):
            return self._generate_within100_continuous_add(config)
        else:
            return self._generate_within100_continuous_subtract(config)

    # 单位换算
    def _generate_yuan_jiao_fen(self, config: QuestionConfig) -> Question:
        """
        元、角、分的单位换算
        例: 6角9分 = 69分 或 6元4角 = 64角
        """
        conversion_type = random.choice(['jiao_fen', 'yuan_jiao', 'yuan_fen'])

        if conversion_type == 'jiao_fen':
            # 角分转分
            jiao = random.randint(1, 9)
            fen = random.randint(0, 9)
            answer = jiao * 10 + fen
            content = f"{jiao}角{fen}分 = ？分"
            answer_str = f"{answer}分"
        elif conversion_type == 'yuan_jiao':
            # 元角转角
            yuan = random.randint(1, 9)
            jiao = random.randint(0, 9)
            answer = yuan * 10 + jiao
            content = f"{yuan}元{jiao}角 = ？角"
            answer_str = f"{answer}角"
        else:
            # 元转分
            yuan = random.randint(1, 9)
            answer = yuan * 100
            content = f"{yuan}元 = ？分"
            answer_str = f"{answer}分"

        return Question(
            index=0,
            content=content,
            answer=answer_str,
            difficulty="medium",
            operation_type="yuan_jiao_fen"
        )

# 创建单例
question_generator = QuestionGenerator()