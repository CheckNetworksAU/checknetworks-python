from typing import Literal

PostProductOrdersNcasBodyVlanMode = Literal['Default-Mapped', 'Tagged']

POST_PRODUCT_ORDERS_NCAS_BODY_VLAN_MODE_VALUES: set[PostProductOrdersNcasBodyVlanMode] = { 'Default-Mapped', 'Tagged',  }

def check_post_product_orders_ncas_body_vlan_mode(value: str) -> PostProductOrdersNcasBodyVlanMode:
    if value in POST_PRODUCT_ORDERS_NCAS_BODY_VLAN_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_PRODUCT_ORDERS_NCAS_BODY_VLAN_MODE_VALUES!r}")
