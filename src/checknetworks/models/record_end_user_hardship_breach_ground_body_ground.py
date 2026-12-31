from typing import Literal

RecordEndUserHardshipBreachGroundBodyGround = Literal['customer_agrees', 'customer_contacted', 'unable_or_unwilling']

RECORD_END_USER_HARDSHIP_BREACH_GROUND_BODY_GROUND_VALUES: set[RecordEndUserHardshipBreachGroundBodyGround] = { 'customer_agrees', 'customer_contacted', 'unable_or_unwilling',  }

def check_record_end_user_hardship_breach_ground_body_ground(value: str) -> RecordEndUserHardshipBreachGroundBodyGround:
    if value in RECORD_END_USER_HARDSHIP_BREACH_GROUND_BODY_GROUND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RECORD_END_USER_HARDSHIP_BREACH_GROUND_BODY_GROUND_VALUES!r}")
