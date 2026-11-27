from typing import Literal

ProductOrderOrderType = Literal['Connect', 'Disconnect', 'Modify']

PRODUCT_ORDER_ORDER_TYPE_VALUES: set[ProductOrderOrderType] = { 'Connect', 'Disconnect', 'Modify',  }

def check_product_order_order_type(value: str) -> ProductOrderOrderType:
    if value in PRODUCT_ORDER_ORDER_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRODUCT_ORDER_ORDER_TYPE_VALUES!r}")
