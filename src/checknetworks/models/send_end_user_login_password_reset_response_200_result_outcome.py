from typing import Literal

SendEndUserLoginPasswordResetResponse200ResultOutcome = Literal['held', 'sent', 'sent_to_safe_contact', 'throttled']

SEND_END_USER_LOGIN_PASSWORD_RESET_RESPONSE_200_RESULT_OUTCOME_VALUES: set[SendEndUserLoginPasswordResetResponse200ResultOutcome] = { 'held', 'sent', 'sent_to_safe_contact', 'throttled',  }

def check_send_end_user_login_password_reset_response_200_result_outcome(value: str) -> SendEndUserLoginPasswordResetResponse200ResultOutcome:
    if value in SEND_END_USER_LOGIN_PASSWORD_RESET_RESPONSE_200_RESULT_OUTCOME_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SEND_END_USER_LOGIN_PASSWORD_RESET_RESPONSE_200_RESULT_OUTCOME_VALUES!r}")
