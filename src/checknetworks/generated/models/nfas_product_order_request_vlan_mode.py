from typing import Literal

NfasProductOrderRequestVlanMode = Literal['Default-Mapped', 'Tagged']

NFAS_PRODUCT_ORDER_REQUEST_VLAN_MODE_VALUES: set[NfasProductOrderRequestVlanMode] = { 'Default-Mapped', 'Tagged',  }

def check_nfas_product_order_request_vlan_mode(value: str) -> NfasProductOrderRequestVlanMode:
    if value in NFAS_PRODUCT_ORDER_REQUEST_VLAN_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NFAS_PRODUCT_ORDER_REQUEST_VLAN_MODE_VALUES!r}")
