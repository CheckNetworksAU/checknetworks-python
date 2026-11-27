from typing import Literal

OpticommOrderProductPriorityAssist = Literal['No', 'Yes']

OPTICOMM_ORDER_PRODUCT_PRIORITY_ASSIST_VALUES: set[OpticommOrderProductPriorityAssist] = { 'No', 'Yes',  }

def check_opticomm_order_product_priority_assist(value: str) -> OpticommOrderProductPriorityAssist:
    if value in OPTICOMM_ORDER_PRODUCT_PRIORITY_ASSIST_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {OPTICOMM_ORDER_PRODUCT_PRIORITY_ASSIST_VALUES!r}")
