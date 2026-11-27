from typing import Literal

GetAccountResponse200ResultStatus = Literal['Active', 'Suspended', 'Terminated']

GET_ACCOUNT_RESPONSE_200_RESULT_STATUS_VALUES: set[GetAccountResponse200ResultStatus] = { 'Active', 'Suspended', 'Terminated',  }

def check_get_account_response_200_result_status(value: str) -> GetAccountResponse200ResultStatus:
    if value in GET_ACCOUNT_RESPONSE_200_RESULT_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ACCOUNT_RESPONSE_200_RESULT_STATUS_VALUES!r}")
