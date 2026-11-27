from typing import Literal

NfasProductOrderRequestUnidPortIdType2Type1 = Literal['1', '2', '3', '4']

NFAS_PRODUCT_ORDER_REQUEST_UNID_PORT_ID_TYPE_2_TYPE_1_VALUES: set[NfasProductOrderRequestUnidPortIdType2Type1] = { '1', '2', '3', '4',  }

def check_nfas_product_order_request_unid_port_id_type_2_type_1(value: str) -> NfasProductOrderRequestUnidPortIdType2Type1:
    if value in NFAS_PRODUCT_ORDER_REQUEST_UNID_PORT_ID_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NFAS_PRODUCT_ORDER_REQUEST_UNID_PORT_ID_TYPE_2_TYPE_1_VALUES!r}")
