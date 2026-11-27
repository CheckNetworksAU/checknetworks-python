from typing import Literal

SendSmsResponse202ResultStatus = Literal['pending']

SEND_SMS_RESPONSE_202_RESULT_STATUS_VALUES: set[SendSmsResponse202ResultStatus] = { 'pending',  }

def check_send_sms_response_202_result_status(value: str) -> SendSmsResponse202ResultStatus:
    if value in SEND_SMS_RESPONSE_202_RESULT_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SEND_SMS_RESPONSE_202_RESULT_STATUS_VALUES!r}")
