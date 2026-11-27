from typing import Literal

OrderHistoryEventType = Literal['OrderStateChangeNotification']

ORDER_HISTORY_EVENT_TYPE_VALUES: set[OrderHistoryEventType] = { 'OrderStateChangeNotification',  }

def check_order_history_event_type(value: str) -> OrderHistoryEventType:
    if value in ORDER_HISTORY_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ORDER_HISTORY_EVENT_TYPE_VALUES!r}")
