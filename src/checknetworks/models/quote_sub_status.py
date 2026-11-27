from typing import Literal

QuoteSubStatus = Literal['Pending']

QUOTE_SUB_STATUS_VALUES: set[QuoteSubStatus] = { 'Pending',  }

def check_quote_sub_status(value: str) -> QuoteSubStatus:
    if value in QUOTE_SUB_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {QUOTE_SUB_STATUS_VALUES!r}")
