from typing import Literal

ProductResultStatus = Literal['Active', 'Deleted', 'Held', 'InProgress', 'New', 'Pending']

PRODUCT_RESULT_STATUS_VALUES: set[ProductResultStatus] = { 'Active', 'Deleted', 'Held', 'InProgress', 'New', 'Pending',  }

def check_product_result_status(value: str) -> ProductResultStatus:
    if value in PRODUCT_RESULT_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRODUCT_RESULT_STATUS_VALUES!r}")
