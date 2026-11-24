from typing import Literal

NfasProductOrderRequestFromPortId = Literal['1', '2', '3', '4']

NFAS_PRODUCT_ORDER_REQUEST_FROM_PORT_ID_VALUES: set[NfasProductOrderRequestFromPortId] = { '1', '2', '3', '4',  }

def check_nfas_product_order_request_from_port_id(value: str) -> NfasProductOrderRequestFromPortId:
    if value in NFAS_PRODUCT_ORDER_REQUEST_FROM_PORT_ID_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NFAS_PRODUCT_ORDER_REQUEST_FROM_PORT_ID_VALUES!r}")
