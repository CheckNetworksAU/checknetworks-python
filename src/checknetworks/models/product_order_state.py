from typing import Literal

ProductOrderState = Literal['Acknowledged', 'Cancelled', 'Complete', 'InProgress', 'PendingReview', 'Rejected']

PRODUCT_ORDER_STATE_VALUES: set[ProductOrderState] = { 'Acknowledged', 'Cancelled', 'Complete', 'InProgress', 'PendingReview', 'Rejected',  }

def check_product_order_state(value: str) -> ProductOrderState:
    if value in PRODUCT_ORDER_STATE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRODUCT_ORDER_STATE_VALUES!r}")
