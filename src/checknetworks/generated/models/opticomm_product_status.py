from typing import Literal

OpticommProductStatus = Literal['aborted', 'active', 'cancelled', 'created', 'pendingActive', 'pendingTerminate', 'suspended', 'terminated']

OPTICOMM_PRODUCT_STATUS_VALUES: set[OpticommProductStatus] = { 'aborted', 'active', 'cancelled', 'created', 'pendingActive', 'pendingTerminate', 'suspended', 'terminated',  }

def check_opticomm_product_status(value: str) -> OpticommProductStatus:
    if value in OPTICOMM_PRODUCT_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {OPTICOMM_PRODUCT_STATUS_VALUES!r}")
