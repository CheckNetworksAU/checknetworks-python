from typing import Literal

PostProductOrdersNhasBodyVlanMode = Literal['Default-Mapped', 'Tagged']

POST_PRODUCT_ORDERS_NHAS_BODY_VLAN_MODE_VALUES: set[PostProductOrdersNhasBodyVlanMode] = { 'Default-Mapped', 'Tagged',  }

def check_post_product_orders_nhas_body_vlan_mode(value: str) -> PostProductOrdersNhasBodyVlanMode:
    if value in POST_PRODUCT_ORDERS_NHAS_BODY_VLAN_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_PRODUCT_ORDERS_NHAS_BODY_VLAN_MODE_VALUES!r}")
