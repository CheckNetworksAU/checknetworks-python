from typing import Literal

EndUserSafetyReversalStatus = Literal['equivalent_offered', 'not_permitted', 'open', 'restored']

END_USER_SAFETY_REVERSAL_STATUS_VALUES: set[EndUserSafetyReversalStatus] = { 'equivalent_offered', 'not_permitted', 'open', 'restored',  }

def check_end_user_safety_reversal_status(value: str) -> EndUserSafetyReversalStatus:
    if value in END_USER_SAFETY_REVERSAL_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_SAFETY_REVERSAL_STATUS_VALUES!r}")
