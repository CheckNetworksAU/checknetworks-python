from typing import Literal

HoldNumberResponse201ResultType = Literal['fixed', 'local_rate_1300', 'mobile', 'nz_0800', 'nz_geographic', 'nz_mobile', 'toll_free_1800']

HOLD_NUMBER_RESPONSE_201_RESULT_TYPE_VALUES: set[HoldNumberResponse201ResultType] = { 'fixed', 'local_rate_1300', 'mobile', 'nz_0800', 'nz_geographic', 'nz_mobile', 'toll_free_1800',  }

def check_hold_number_response_201_result_type(value: str) -> HoldNumberResponse201ResultType:
    if value in HOLD_NUMBER_RESPONSE_201_RESULT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {HOLD_NUMBER_RESPONSE_201_RESULT_TYPE_VALUES!r}")
