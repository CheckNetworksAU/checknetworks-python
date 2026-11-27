from typing import Literal

QuoteStatus = Literal['Acknowledged', 'Cancelled', 'Closed', 'Complete', 'Expired', 'InProgress', 'Rejected']

QUOTE_STATUS_VALUES: set[QuoteStatus] = { 'Acknowledged', 'Cancelled', 'Closed', 'Complete', 'Expired', 'InProgress', 'Rejected',  }

def check_quote_status(value: str) -> QuoteStatus:
    if value in QUOTE_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {QUOTE_STATUS_VALUES!r}")
