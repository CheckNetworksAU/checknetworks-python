from typing import Literal

OrderStateEventSubState = Literal['Held', 'Pending']

ORDER_STATE_EVENT_SUB_STATE_VALUES: set[OrderStateEventSubState] = { 'Held', 'Pending',  }

def check_order_state_event_sub_state(value: str) -> OrderStateEventSubState:
    if value in ORDER_STATE_EVENT_SUB_STATE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ORDER_STATE_EVENT_SUB_STATE_VALUES!r}")
