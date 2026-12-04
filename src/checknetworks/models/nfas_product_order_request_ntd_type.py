from typing import Literal

NfasProductOrderRequestNtdType = Literal['1_PORT', '4_PORT']

NFAS_PRODUCT_ORDER_REQUEST_NTD_TYPE_VALUES: set[NfasProductOrderRequestNtdType] = { '1_PORT', '4_PORT',  }

def check_nfas_product_order_request_ntd_type(value: str) -> NfasProductOrderRequestNtdType:
    if value in NFAS_PRODUCT_ORDER_REQUEST_NTD_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NFAS_PRODUCT_ORDER_REQUEST_NTD_TYPE_VALUES!r}")
