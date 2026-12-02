from typing import Literal

CreateEnterpriseEthernetOrderBodyBandwidth = Literal[250, 500, 1000]

CREATE_ENTERPRISE_ETHERNET_ORDER_BODY_BANDWIDTH_VALUES: set[CreateEnterpriseEthernetOrderBodyBandwidth] = { 250, 500, 1000,  }

def check_create_enterprise_ethernet_order_body_bandwidth(value: int) -> CreateEnterpriseEthernetOrderBodyBandwidth:
    if value in CREATE_ENTERPRISE_ETHERNET_ORDER_BODY_BANDWIDTH_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_ENTERPRISE_ETHERNET_ORDER_BODY_BANDWIDTH_VALUES!r}")
