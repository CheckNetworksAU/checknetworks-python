from typing import Literal

IssueOtpIntegrationTokenResponse201ResultScope = Literal['otp:send']

ISSUE_OTP_INTEGRATION_TOKEN_RESPONSE_201_RESULT_SCOPE_VALUES: set[IssueOtpIntegrationTokenResponse201ResultScope] = { 'otp:send',  }

def check_issue_otp_integration_token_response_201_result_scope(value: str) -> IssueOtpIntegrationTokenResponse201ResultScope:
    if value in ISSUE_OTP_INTEGRATION_TOKEN_RESPONSE_201_RESULT_SCOPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ISSUE_OTP_INTEGRATION_TOKEN_RESPONSE_201_RESULT_SCOPE_VALUES!r}")
