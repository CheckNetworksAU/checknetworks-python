from typing import Literal

OrderItemAction = Literal['ADD', 'DELETE', 'MODIFY', 'NO CHANGE']

ORDER_ITEM_ACTION_VALUES: set[OrderItemAction] = { 'ADD', 'DELETE', 'MODIFY', 'NO CHANGE',  }

def check_order_item_action(value: str) -> OrderItemAction:
    if value in ORDER_ITEM_ACTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ORDER_ITEM_ACTION_VALUES!r}")
