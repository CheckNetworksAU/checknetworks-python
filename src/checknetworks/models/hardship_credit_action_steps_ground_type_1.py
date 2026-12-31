from typing import Literal

HardshipCreditActionStepsGroundType1 = Literal['customer_agrees', 'customer_contacted', 'unable_or_unwilling']

HARDSHIP_CREDIT_ACTION_STEPS_GROUND_TYPE_1_VALUES: set[HardshipCreditActionStepsGroundType1] = { 'customer_agrees', 'customer_contacted', 'unable_or_unwilling',  }

def check_hardship_credit_action_steps_ground_type_1(value: str) -> HardshipCreditActionStepsGroundType1:
    if value in HARDSHIP_CREDIT_ACTION_STEPS_GROUND_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {HARDSHIP_CREDIT_ACTION_STEPS_GROUND_TYPE_1_VALUES!r}")
