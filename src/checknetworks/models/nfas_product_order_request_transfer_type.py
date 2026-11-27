from typing import Literal

NfasProductOrderRequestTransferType = Literal['Connect Outstanding', 'Service Transfer', 'Service Transfer Reversal']

NFAS_PRODUCT_ORDER_REQUEST_TRANSFER_TYPE_VALUES: set[NfasProductOrderRequestTransferType] = { 'Connect Outstanding', 'Service Transfer', 'Service Transfer Reversal',  }

def check_nfas_product_order_request_transfer_type(value: str) -> NfasProductOrderRequestTransferType:
    if value in NFAS_PRODUCT_ORDER_REQUEST_TRANSFER_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NFAS_PRODUCT_ORDER_REQUEST_TRANSFER_TYPE_VALUES!r}")
