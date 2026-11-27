from typing import Literal

SupportingProductReferencePriorityAssist = Literal['No', 'Yes']

SUPPORTING_PRODUCT_REFERENCE_PRIORITY_ASSIST_VALUES: set[SupportingProductReferencePriorityAssist] = { 'No', 'Yes',  }

def check_supporting_product_reference_priority_assist(value: str) -> SupportingProductReferencePriorityAssist:
    if value in SUPPORTING_PRODUCT_REFERENCE_PRIORITY_ASSIST_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SUPPORTING_PRODUCT_REFERENCE_PRIORITY_ASSIST_VALUES!r}")
