from typing import Literal

HangUpCallResponse202ResultStatus = Literal['ended']

HANG_UP_CALL_RESPONSE_202_RESULT_STATUS_VALUES: set[HangUpCallResponse202ResultStatus] = { 'ended',  }

def check_hang_up_call_response_202_result_status(value: str) -> HangUpCallResponse202ResultStatus:
    if value in HANG_UP_CALL_RESPONSE_202_RESULT_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {HANG_UP_CALL_RESPONSE_202_RESULT_STATUS_VALUES!r}")
