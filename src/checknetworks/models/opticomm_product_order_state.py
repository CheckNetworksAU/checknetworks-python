from typing import Literal

OpticommProductOrderState = Literal['Acknowledged', 'Cancelled', 'Complete', 'In Progress', 'Rejected']

OPTICOMM_PRODUCT_ORDER_STATE_VALUES: set[OpticommProductOrderState] = { 'Acknowledged', 'Cancelled', 'Complete', 'In Progress', 'Rejected',  }

def check_opticomm_product_order_state(value: str) -> OpticommProductOrderState:
    if value in OPTICOMM_PRODUCT_ORDER_STATE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {OPTICOMM_PRODUCT_ORDER_STATE_VALUES!r}")
