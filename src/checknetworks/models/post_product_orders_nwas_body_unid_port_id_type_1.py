from typing import Literal

PostProductOrdersNwasBodyUnidPortIdType1 = Literal['1', '2', '3', '4']

POST_PRODUCT_ORDERS_NWAS_BODY_UNID_PORT_ID_TYPE_1_VALUES: set[PostProductOrdersNwasBodyUnidPortIdType1] = { '1', '2', '3', '4',  }

def check_post_product_orders_nwas_body_unid_port_id_type_1(value: str) -> PostProductOrdersNwasBodyUnidPortIdType1:
    if value in POST_PRODUCT_ORDERS_NWAS_BODY_UNID_PORT_ID_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_PRODUCT_ORDERS_NWAS_BODY_UNID_PORT_ID_TYPE_1_VALUES!r}")
