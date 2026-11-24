from typing import Literal

ListAccountCallRatesFormat = Literal['csv']

LIST_ACCOUNT_CALL_RATES_FORMAT_VALUES: set[ListAccountCallRatesFormat] = { 'csv',  }

def check_list_account_call_rates_format(value: str) -> ListAccountCallRatesFormat:
    if value in LIST_ACCOUNT_CALL_RATES_FORMAT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_ACCOUNT_CALL_RATES_FORMAT_VALUES!r}")
