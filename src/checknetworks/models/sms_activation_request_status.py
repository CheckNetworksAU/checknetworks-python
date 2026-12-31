from typing import Literal

SmsActivationRequestStatus = Literal['active', 'declined', 'in_review', 'requested', 'suspended']

SMS_ACTIVATION_REQUEST_STATUS_VALUES: set[SmsActivationRequestStatus] = { 'active', 'declined', 'in_review', 'requested', 'suspended',  }

def check_sms_activation_request_status(value: str) -> SmsActivationRequestStatus:
    if value in SMS_ACTIVATION_REQUEST_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SMS_ACTIVATION_REQUEST_STATUS_VALUES!r}")
