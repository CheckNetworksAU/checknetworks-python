from typing import Literal

NcasProductOrderRequestTransferType = Literal['Connect Outstanding', 'Service Transfer', 'Service Transfer Reversal']

NCAS_PRODUCT_ORDER_REQUEST_TRANSFER_TYPE_VALUES: set[NcasProductOrderRequestTransferType] = { 'Connect Outstanding', 'Service Transfer', 'Service Transfer Reversal',  }

def check_ncas_product_order_request_transfer_type(value: str) -> NcasProductOrderRequestTransferType:
    if value in NCAS_PRODUCT_ORDER_REQUEST_TRANSFER_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NCAS_PRODUCT_ORDER_REQUEST_TRANSFER_TYPE_VALUES!r}")
