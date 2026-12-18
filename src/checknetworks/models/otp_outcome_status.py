from typing import Literal

OtpOutcomeStatus = Literal['accepted']

OTP_OUTCOME_STATUS_VALUES: set[OtpOutcomeStatus] = { 'accepted',  }

def check_otp_outcome_status(value: str) -> OtpOutcomeStatus:
    if value in OTP_OUTCOME_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {OTP_OUTCOME_STATUS_VALUES!r}")
