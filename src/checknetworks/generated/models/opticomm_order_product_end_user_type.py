from typing import Literal

OpticommOrderProductEndUserType = Literal['Business', 'Residential']

OPTICOMM_ORDER_PRODUCT_END_USER_TYPE_VALUES: set[OpticommOrderProductEndUserType] = { 'Business', 'Residential',  }

def check_opticomm_order_product_end_user_type(value: str) -> OpticommOrderProductEndUserType:
    if value in OPTICOMM_ORDER_PRODUCT_END_USER_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {OPTICOMM_ORDER_PRODUCT_END_USER_TYPE_VALUES!r}")
