from typing import Literal

NwasProductOrderRequestVlanMode = Literal['Default-Mapped', 'Tagged']

NWAS_PRODUCT_ORDER_REQUEST_VLAN_MODE_VALUES: set[NwasProductOrderRequestVlanMode] = { 'Default-Mapped', 'Tagged',  }

def check_nwas_product_order_request_vlan_mode(value: str) -> NwasProductOrderRequestVlanMode:
    if value in NWAS_PRODUCT_ORDER_REQUEST_VLAN_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NWAS_PRODUCT_ORDER_REQUEST_VLAN_MODE_VALUES!r}")
