from typing import Literal

GetAccountUsageByEndUserFormat = Literal['csv', 'json']

GET_ACCOUNT_USAGE_BY_END_USER_FORMAT_VALUES: set[GetAccountUsageByEndUserFormat] = { 'csv', 'json',  }

def check_get_account_usage_by_end_user_format(value: str) -> GetAccountUsageByEndUserFormat:
    if value in GET_ACCOUNT_USAGE_BY_END_USER_FORMAT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ACCOUNT_USAGE_BY_END_USER_FORMAT_VALUES!r}")
