from typing import Literal

ListXeroQueueState = Literal['failed', 'partial', 'unmatched', 'waiting']

LIST_XERO_QUEUE_STATE_VALUES: set[ListXeroQueueState] = { 'failed', 'partial', 'unmatched', 'waiting',  }

def check_list_xero_queue_state(value: str) -> ListXeroQueueState:
    if value in LIST_XERO_QUEUE_STATE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_XERO_QUEUE_STATE_VALUES!r}")
