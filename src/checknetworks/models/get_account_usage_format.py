from typing import Literal

GetAccountUsageFormat = Literal['csv', 'json']

GET_ACCOUNT_USAGE_FORMAT_VALUES: set[GetAccountUsageFormat] = { 'csv', 'json',  }

def check_get_account_usage_format(value: str) -> GetAccountUsageFormat:
    if value in GET_ACCOUNT_USAGE_FORMAT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ACCOUNT_USAGE_FORMAT_VALUES!r}")
