from typing import Literal

OpticommProductOrderOrderItemAction = Literal['ADD', 'DELETE', 'MODIFY', 'NO CHANGE']

OPTICOMM_PRODUCT_ORDER_ORDER_ITEM_ACTION_VALUES: set[OpticommProductOrderOrderItemAction] = { 'ADD', 'DELETE', 'MODIFY', 'NO CHANGE',  }

def check_opticomm_product_order_order_item_action(value: str) -> OpticommProductOrderOrderItemAction:
    if value in OPTICOMM_PRODUCT_ORDER_ORDER_ITEM_ACTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {OPTICOMM_PRODUCT_ORDER_ORDER_ITEM_ACTION_VALUES!r}")
