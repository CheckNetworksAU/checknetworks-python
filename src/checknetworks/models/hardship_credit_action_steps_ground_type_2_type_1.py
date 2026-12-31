from typing import Literal

HardshipCreditActionStepsGroundType2Type1 = Literal['customer_agrees', 'customer_contacted', 'unable_or_unwilling']

HARDSHIP_CREDIT_ACTION_STEPS_GROUND_TYPE_2_TYPE_1_VALUES: set[HardshipCreditActionStepsGroundType2Type1] = { 'customer_agrees', 'customer_contacted', 'unable_or_unwilling',  }

def check_hardship_credit_action_steps_ground_type_2_type_1(value: str) -> HardshipCreditActionStepsGroundType2Type1:
    if value in HARDSHIP_CREDIT_ACTION_STEPS_GROUND_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {HARDSHIP_CREDIT_ACTION_STEPS_GROUND_TYPE_2_TYPE_1_VALUES!r}")
