from typing import Literal

EnterpriseEthernetOrderBandwidth = Literal[250, 500, 1000]

ENTERPRISE_ETHERNET_ORDER_BANDWIDTH_VALUES: set[EnterpriseEthernetOrderBandwidth] = { 250, 500, 1000,  }

def check_enterprise_ethernet_order_bandwidth(value: int) -> EnterpriseEthernetOrderBandwidth:
    if value in ENTERPRISE_ETHERNET_ORDER_BANDWIDTH_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ENTERPRISE_ETHERNET_ORDER_BANDWIDTH_VALUES!r}")
