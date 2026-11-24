from typing import Literal

CreateAccountUserResponse202ResultStatus = Literal['pending']

CREATE_ACCOUNT_USER_RESPONSE_202_RESULT_STATUS_VALUES: set[CreateAccountUserResponse202ResultStatus] = { 'pending',  }

def check_create_account_user_response_202_result_status(value: str) -> CreateAccountUserResponse202ResultStatus:
    if value in CREATE_ACCOUNT_USER_RESPONSE_202_RESULT_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_ACCOUNT_USER_RESPONSE_202_RESULT_STATUS_VALUES!r}")
