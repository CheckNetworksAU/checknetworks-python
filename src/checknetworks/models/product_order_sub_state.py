from typing import Literal

ProductOrderSubState = Literal['Held', 'Pending']

PRODUCT_ORDER_SUB_STATE_VALUES: set[ProductOrderSubState] = { 'Held', 'Pending',  }

def check_product_order_sub_state(value: str) -> ProductOrderSubState:
    if value in PRODUCT_ORDER_SUB_STATE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRODUCT_ORDER_SUB_STATE_VALUES!r}")
