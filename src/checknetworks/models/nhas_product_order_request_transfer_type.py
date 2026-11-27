from typing import Literal

NhasProductOrderRequestTransferType = Literal['Connect Outstanding', 'Service Transfer', 'Service Transfer Reversal']

NHAS_PRODUCT_ORDER_REQUEST_TRANSFER_TYPE_VALUES: set[NhasProductOrderRequestTransferType] = { 'Connect Outstanding', 'Service Transfer', 'Service Transfer Reversal',  }

def check_nhas_product_order_request_transfer_type(value: str) -> NhasProductOrderRequestTransferType:
    if value in NHAS_PRODUCT_ORDER_REQUEST_TRANSFER_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NHAS_PRODUCT_ORDER_REQUEST_TRANSFER_TYPE_VALUES!r}")
