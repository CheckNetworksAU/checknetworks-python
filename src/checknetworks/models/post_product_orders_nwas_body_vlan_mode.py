from typing import Literal

PostProductOrdersNwasBodyVlanMode = Literal['Default-Mapped', 'Tagged']

POST_PRODUCT_ORDERS_NWAS_BODY_VLAN_MODE_VALUES: set[PostProductOrdersNwasBodyVlanMode] = { 'Default-Mapped', 'Tagged',  }

def check_post_product_orders_nwas_body_vlan_mode(value: str) -> PostProductOrdersNwasBodyVlanMode:
    if value in POST_PRODUCT_ORDERS_NWAS_BODY_VLAN_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_PRODUCT_ORDERS_NWAS_BODY_VLAN_MODE_VALUES!r}")
