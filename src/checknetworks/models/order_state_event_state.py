from typing import Literal

OrderStateEventState = Literal['Acknowledged', 'Cancelled', 'Complete', 'InProgress', 'Rejected']

ORDER_STATE_EVENT_STATE_VALUES: set[OrderStateEventState] = { 'Acknowledged', 'Cancelled', 'Complete', 'InProgress', 'Rejected',  }

def check_order_state_event_state(value: str) -> OrderStateEventState:
    if value in ORDER_STATE_EVENT_STATE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ORDER_STATE_EVENT_STATE_VALUES!r}")
