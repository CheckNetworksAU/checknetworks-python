from typing import Literal

NcasProductOrderRequestVlanMode = Literal['Default-Mapped', 'Tagged']

NCAS_PRODUCT_ORDER_REQUEST_VLAN_MODE_VALUES: set[NcasProductOrderRequestVlanMode] = { 'Default-Mapped', 'Tagged',  }

def check_ncas_product_order_request_vlan_mode(value: str) -> NcasProductOrderRequestVlanMode:
    if value in NCAS_PRODUCT_ORDER_REQUEST_VLAN_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NCAS_PRODUCT_ORDER_REQUEST_VLAN_MODE_VALUES!r}")
