from typing import Literal

SuspendEndUserBodyReasonType = Literal['fraudOrCreditRisk', 'nonPayment', 'other']

SUSPEND_END_USER_BODY_REASON_TYPE_VALUES: set[SuspendEndUserBodyReasonType] = { 'fraudOrCreditRisk', 'nonPayment', 'other',  }

def check_suspend_end_user_body_reason_type(value: str) -> SuspendEndUserBodyReasonType:
    if value in SUSPEND_END_USER_BODY_REASON_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SUSPEND_END_USER_BODY_REASON_TYPE_VALUES!r}")
