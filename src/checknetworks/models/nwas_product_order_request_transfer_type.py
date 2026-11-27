from typing import Literal

NwasProductOrderRequestTransferType = Literal['Connect Outstanding', 'Service Transfer', 'Service Transfer Reversal']

NWAS_PRODUCT_ORDER_REQUEST_TRANSFER_TYPE_VALUES: set[NwasProductOrderRequestTransferType] = { 'Connect Outstanding', 'Service Transfer', 'Service Transfer Reversal',  }

def check_nwas_product_order_request_transfer_type(value: str) -> NwasProductOrderRequestTransferType:
    if value in NWAS_PRODUCT_ORDER_REQUEST_TRANSFER_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NWAS_PRODUCT_ORDER_REQUEST_TRANSFER_TYPE_VALUES!r}")
