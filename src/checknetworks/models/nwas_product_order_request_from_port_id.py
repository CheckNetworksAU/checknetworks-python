from typing import Literal

NwasProductOrderRequestFromPortId = Literal['1', '2', '3', '4']

NWAS_PRODUCT_ORDER_REQUEST_FROM_PORT_ID_VALUES: set[NwasProductOrderRequestFromPortId] = { '1', '2', '3', '4',  }

def check_nwas_product_order_request_from_port_id(value: str) -> NwasProductOrderRequestFromPortId:
    if value in NWAS_PRODUCT_ORDER_REQUEST_FROM_PORT_ID_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NWAS_PRODUCT_ORDER_REQUEST_FROM_PORT_ID_VALUES!r}")
