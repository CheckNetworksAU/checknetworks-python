from typing import Literal

OpticommProductPriorityAssist = Literal['No', 'Yes']

OPTICOMM_PRODUCT_PRIORITY_ASSIST_VALUES: set[OpticommProductPriorityAssist] = { 'No', 'Yes',  }

def check_opticomm_product_priority_assist(value: str) -> OpticommProductPriorityAssist:
    if value in OPTICOMM_PRODUCT_PRIORITY_ASSIST_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {OPTICOMM_PRODUCT_PRIORITY_ASSIST_VALUES!r}")
