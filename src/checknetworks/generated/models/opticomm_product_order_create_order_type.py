from typing import Literal

OpticommProductOrderCreateOrderType = Literal['Connect', 'Disconnect', 'Modify']

OPTICOMM_PRODUCT_ORDER_CREATE_ORDER_TYPE_VALUES: set[OpticommProductOrderCreateOrderType] = { 'Connect', 'Disconnect', 'Modify',  }

def check_opticomm_product_order_create_order_type(value: str) -> OpticommProductOrderCreateOrderType:
    if value in OPTICOMM_PRODUCT_ORDER_CREATE_ORDER_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {OPTICOMM_PRODUCT_ORDER_CREATE_ORDER_TYPE_VALUES!r}")
