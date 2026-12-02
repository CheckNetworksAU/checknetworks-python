from typing import Literal

EnterpriseEthernetOrderMounting = Literal['Rack', 'Wall']

ENTERPRISE_ETHERNET_ORDER_MOUNTING_VALUES: set[EnterpriseEthernetOrderMounting] = { 'Rack', 'Wall',  }

def check_enterprise_ethernet_order_mounting(value: str) -> EnterpriseEthernetOrderMounting:
    if value in ENTERPRISE_ETHERNET_ORDER_MOUNTING_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ENTERPRISE_ETHERNET_ORDER_MOUNTING_VALUES!r}")
