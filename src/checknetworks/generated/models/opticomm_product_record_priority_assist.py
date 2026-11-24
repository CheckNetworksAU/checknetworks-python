from typing import Literal

OpticommProductRecordPriorityAssist = Literal['No', 'Yes']

OPTICOMM_PRODUCT_RECORD_PRIORITY_ASSIST_VALUES: set[OpticommProductRecordPriorityAssist] = { 'No', 'Yes',  }

def check_opticomm_product_record_priority_assist(value: str) -> OpticommProductRecordPriorityAssist:
    if value in OPTICOMM_PRODUCT_RECORD_PRIORITY_ASSIST_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {OPTICOMM_PRODUCT_RECORD_PRIORITY_ASSIST_VALUES!r}")
