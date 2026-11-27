from typing import Literal

OpticommOrderProductTransferType = Literal['Service Transfer', 'Service Transfer Reversal']

OPTICOMM_ORDER_PRODUCT_TRANSFER_TYPE_VALUES: set[OpticommOrderProductTransferType] = { 'Service Transfer', 'Service Transfer Reversal',  }

def check_opticomm_order_product_transfer_type(value: str) -> OpticommOrderProductTransferType:
    if value in OPTICOMM_ORDER_PRODUCT_TRANSFER_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {OPTICOMM_ORDER_PRODUCT_TRANSFER_TYPE_VALUES!r}")
