from typing import Literal

XeroQueueEntryDirection = Literal['credit', 'debit']

XERO_QUEUE_ENTRY_DIRECTION_VALUES: set[XeroQueueEntryDirection] = { 'credit', 'debit',  }

def check_xero_queue_entry_direction(value: str) -> XeroQueueEntryDirection:
    if value in XERO_QUEUE_ENTRY_DIRECTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {XERO_QUEUE_ENTRY_DIRECTION_VALUES!r}")
