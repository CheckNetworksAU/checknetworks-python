from typing import Literal

QuoteItemReferenceStatus = Literal['Acknowledged', 'Complete', 'InProgress']

QUOTE_ITEM_REFERENCE_STATUS_VALUES: set[QuoteItemReferenceStatus] = { 'Acknowledged', 'Complete', 'InProgress',  }

def check_quote_item_reference_status(value: str) -> QuoteItemReferenceStatus:
    if value in QUOTE_ITEM_REFERENCE_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {QUOTE_ITEM_REFERENCE_STATUS_VALUES!r}")
