from typing import Literal

NhasProductOrderRequestVlanMode = Literal['Default-Mapped', 'Tagged']

NHAS_PRODUCT_ORDER_REQUEST_VLAN_MODE_VALUES: set[NhasProductOrderRequestVlanMode] = { 'Default-Mapped', 'Tagged',  }

def check_nhas_product_order_request_vlan_mode(value: str) -> NhasProductOrderRequestVlanMode:
    if value in NHAS_PRODUCT_ORDER_REQUEST_VLAN_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NHAS_PRODUCT_ORDER_REQUEST_VLAN_MODE_VALUES!r}")
