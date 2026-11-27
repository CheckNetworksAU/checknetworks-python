from typing import Literal

OpticommProductOrderCreateOrderItemAction = Literal['ADD', 'DELETE', 'MODIFY', 'NO CHANGE']

OPTICOMM_PRODUCT_ORDER_CREATE_ORDER_ITEM_ACTION_VALUES: set[OpticommProductOrderCreateOrderItemAction] = { 'ADD', 'DELETE', 'MODIFY', 'NO CHANGE',  }

def check_opticomm_product_order_create_order_item_action(value: str) -> OpticommProductOrderCreateOrderItemAction:
    if value in OPTICOMM_PRODUCT_ORDER_CREATE_ORDER_ITEM_ACTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {OPTICOMM_PRODUCT_ORDER_CREATE_ORDER_ITEM_ACTION_VALUES!r}")
