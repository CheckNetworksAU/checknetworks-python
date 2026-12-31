from typing import Literal

HardshipCreditActionStepsGroundType3Type1 = Literal['customer_agrees', 'customer_contacted', 'unable_or_unwilling']

HARDSHIP_CREDIT_ACTION_STEPS_GROUND_TYPE_3_TYPE_1_VALUES: set[HardshipCreditActionStepsGroundType3Type1] = { 'customer_agrees', 'customer_contacted', 'unable_or_unwilling',  }

def check_hardship_credit_action_steps_ground_type_3_type_1(value: str) -> HardshipCreditActionStepsGroundType3Type1:
    if value in HARDSHIP_CREDIT_ACTION_STEPS_GROUND_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {HARDSHIP_CREDIT_ACTION_STEPS_GROUND_TYPE_3_TYPE_1_VALUES!r}")
