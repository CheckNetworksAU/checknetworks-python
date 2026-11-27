from typing import Literal

CreateEndUserVerificationCodeBodyChannel = Literal['email', 'sms']

CREATE_END_USER_VERIFICATION_CODE_BODY_CHANNEL_VALUES: set[CreateEndUserVerificationCodeBodyChannel] = { 'email', 'sms',  }

def check_create_end_user_verification_code_body_channel(value: str) -> CreateEndUserVerificationCodeBodyChannel:
    if value in CREATE_END_USER_VERIFICATION_CODE_BODY_CHANNEL_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_END_USER_VERIFICATION_CODE_BODY_CHANNEL_VALUES!r}")
