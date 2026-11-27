from typing import Literal

CancelNumberResponse202ResultStatus = Literal['releasing']

CANCEL_NUMBER_RESPONSE_202_RESULT_STATUS_VALUES: set[CancelNumberResponse202ResultStatus] = { 'releasing',  }

def check_cancel_number_response_202_result_status(value: str) -> CancelNumberResponse202ResultStatus:
    if value in CANCEL_NUMBER_RESPONSE_202_RESULT_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CANCEL_NUMBER_RESPONSE_202_RESULT_STATUS_VALUES!r}")
