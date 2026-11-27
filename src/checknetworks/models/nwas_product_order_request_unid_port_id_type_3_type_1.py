from typing import Literal

NwasProductOrderRequestUnidPortIdType3Type1 = Literal['1', '2', '3', '4']

NWAS_PRODUCT_ORDER_REQUEST_UNID_PORT_ID_TYPE_3_TYPE_1_VALUES: set[NwasProductOrderRequestUnidPortIdType3Type1] = { '1', '2', '3', '4',  }

def check_nwas_product_order_request_unid_port_id_type_3_type_1(value: str) -> NwasProductOrderRequestUnidPortIdType3Type1:
    if value in NWAS_PRODUCT_ORDER_REQUEST_UNID_PORT_ID_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NWAS_PRODUCT_ORDER_REQUEST_UNID_PORT_ID_TYPE_3_TYPE_1_VALUES!r}")
