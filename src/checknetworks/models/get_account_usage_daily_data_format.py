from typing import Literal

GetAccountUsageDailyDataFormat = Literal['csv', 'json']

GET_ACCOUNT_USAGE_DAILY_DATA_FORMAT_VALUES: set[GetAccountUsageDailyDataFormat] = { 'csv', 'json',  }

def check_get_account_usage_daily_data_format(value: str) -> GetAccountUsageDailyDataFormat:
    if value in GET_ACCOUNT_USAGE_DAILY_DATA_FORMAT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ACCOUNT_USAGE_DAILY_DATA_FORMAT_VALUES!r}")
