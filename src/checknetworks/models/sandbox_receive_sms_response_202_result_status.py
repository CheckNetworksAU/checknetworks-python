from typing import Literal

SandboxReceiveSmsResponse202ResultStatus = Literal['queued']

SANDBOX_RECEIVE_SMS_RESPONSE_202_RESULT_STATUS_VALUES: set[SandboxReceiveSmsResponse202ResultStatus] = { 'queued',  }

def check_sandbox_receive_sms_response_202_result_status(value: str) -> SandboxReceiveSmsResponse202ResultStatus:
    if value in SANDBOX_RECEIVE_SMS_RESPONSE_202_RESULT_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SANDBOX_RECEIVE_SMS_RESPONSE_202_RESULT_STATUS_VALUES!r}")
