from typing import Literal

OpticommProductOrderOrderType = Literal['Connect', 'Disconnect', 'Modify']

OPTICOMM_PRODUCT_ORDER_ORDER_TYPE_VALUES: set[OpticommProductOrderOrderType] = { 'Connect', 'Disconnect', 'Modify',  }

def check_opticomm_product_order_order_type(value: str) -> OpticommProductOrderOrderType:
    if value in OPTICOMM_PRODUCT_ORDER_ORDER_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {OPTICOMM_PRODUCT_ORDER_ORDER_TYPE_VALUES!r}")
