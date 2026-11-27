from typing import Literal

XeroQueueEntryState = Literal['failed', 'partial', 'unmatched', 'waiting']

XERO_QUEUE_ENTRY_STATE_VALUES: set[XeroQueueEntryState] = { 'failed', 'partial', 'unmatched', 'waiting',  }

def check_xero_queue_entry_state(value: str) -> XeroQueueEntryState:
    if value in XERO_QUEUE_ENTRY_STATE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {XERO_QUEUE_ENTRY_STATE_VALUES!r}")
