from typing import Literal

PostProductOrdersNwasBodyFromPortId = Literal['1', '2', '3', '4']

POST_PRODUCT_ORDERS_NWAS_BODY_FROM_PORT_ID_VALUES: set[PostProductOrdersNwasBodyFromPortId] = { '1', '2', '3', '4',  }

def check_post_product_orders_nwas_body_from_port_id(value: str) -> PostProductOrdersNwasBodyFromPortId:
    if value in POST_PRODUCT_ORDERS_NWAS_BODY_FROM_PORT_ID_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_PRODUCT_ORDERS_NWAS_BODY_FROM_PORT_ID_VALUES!r}")
