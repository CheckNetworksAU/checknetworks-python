from typing import Literal

EnterpriseEthernetOrderStatus = Literal['Completed', 'Failed', 'InProgress']

ENTERPRISE_ETHERNET_ORDER_STATUS_VALUES: set[EnterpriseEthernetOrderStatus] = { 'Completed', 'Failed', 'InProgress',  }

def check_enterprise_ethernet_order_status(value: str) -> EnterpriseEthernetOrderStatus:
    if value in ENTERPRISE_ETHERNET_ORDER_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ENTERPRISE_ETHERNET_ORDER_STATUS_VALUES!r}")
