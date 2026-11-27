from typing import Literal

OpticommProductOrderSubState = Literal['Held', 'Pending']

OPTICOMM_PRODUCT_ORDER_SUB_STATE_VALUES: set[OpticommProductOrderSubState] = { 'Held', 'Pending',  }

def check_opticomm_product_order_sub_state(value: str) -> OpticommProductOrderSubState:
    if value in OPTICOMM_PRODUCT_ORDER_SUB_STATE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {OPTICOMM_PRODUCT_ORDER_SUB_STATE_VALUES!r}")
