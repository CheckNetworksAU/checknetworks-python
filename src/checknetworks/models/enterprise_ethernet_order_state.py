from typing import Literal

EnterpriseEthernetOrderState = Literal['accepted', 'cancelled', 'complete', 'placed', 'rejected', 'submitted']

ENTERPRISE_ETHERNET_ORDER_STATE_VALUES: set[EnterpriseEthernetOrderState] = { 'accepted', 'cancelled', 'complete', 'placed', 'rejected', 'submitted',  }

def check_enterprise_ethernet_order_state(value: str) -> EnterpriseEthernetOrderState:
    if value in ENTERPRISE_ETHERNET_ORDER_STATE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ENTERPRISE_ETHERNET_ORDER_STATE_VALUES!r}")
