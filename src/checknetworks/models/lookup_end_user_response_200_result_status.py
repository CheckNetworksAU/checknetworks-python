from typing import Literal

LookupEndUserResponse200ResultStatus = Literal['active', 'archived', 'suspended']

LOOKUP_END_USER_RESPONSE_200_RESULT_STATUS_VALUES: set[LookupEndUserResponse200ResultStatus] = { 'active', 'archived', 'suspended',  }

def check_lookup_end_user_response_200_result_status(value: str) -> LookupEndUserResponse200ResultStatus:
    if value in LOOKUP_END_USER_RESPONSE_200_RESULT_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LOOKUP_END_USER_RESPONSE_200_RESULT_STATUS_VALUES!r}")
