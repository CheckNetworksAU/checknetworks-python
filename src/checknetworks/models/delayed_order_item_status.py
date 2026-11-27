from typing import Literal

DelayedOrderItemStatus = Literal['Delayed']

DELAYED_ORDER_ITEM_STATUS_VALUES: set[DelayedOrderItemStatus] = { 'Delayed',  }

def check_delayed_order_item_status(value: str) -> DelayedOrderItemStatus:
    if value in DELAYED_ORDER_ITEM_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DELAYED_ORDER_ITEM_STATUS_VALUES!r}")
