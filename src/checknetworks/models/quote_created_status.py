from typing import Literal

QuoteCreatedStatus = Literal['Acknowledged', 'Cancelled', 'Closed', 'Complete', 'Expired', 'InProgress', 'Rejected']

QUOTE_CREATED_STATUS_VALUES: set[QuoteCreatedStatus] = { 'Acknowledged', 'Cancelled', 'Closed', 'Complete', 'Expired', 'InProgress', 'Rejected',  }

def check_quote_created_status(value: str) -> QuoteCreatedStatus:
    if value in QUOTE_CREATED_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {QUOTE_CREATED_STATUS_VALUES!r}")
