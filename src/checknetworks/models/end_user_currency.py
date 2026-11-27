from typing import Literal

EndUserCurrency = Literal['AUD']

END_USER_CURRENCY_VALUES: set[EndUserCurrency] = { 'AUD',  }

def check_end_user_currency(value: str) -> EndUserCurrency:
    if value in END_USER_CURRENCY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_CURRENCY_VALUES!r}")
