from typing import Literal

CreateEndUserVerificationCodeResponse202ResultChannel = Literal['email', 'sms']

CREATE_END_USER_VERIFICATION_CODE_RESPONSE_202_RESULT_CHANNEL_VALUES: set[CreateEndUserVerificationCodeResponse202ResultChannel] = { 'email', 'sms',  }

def check_create_end_user_verification_code_response_202_result_channel(value: str) -> CreateEndUserVerificationCodeResponse202ResultChannel:
    if value in CREATE_END_USER_VERIFICATION_CODE_RESPONSE_202_RESULT_CHANNEL_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_END_USER_VERIFICATION_CODE_RESPONSE_202_RESULT_CHANNEL_VALUES!r}")
