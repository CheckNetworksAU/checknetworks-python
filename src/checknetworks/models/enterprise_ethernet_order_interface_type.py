from typing import Literal

EnterpriseEthernetOrderInterfaceType = Literal['1000Base-LX (Fibre)', '1000Base-T (Copper)', '10GBase-LR (Fibre)']

ENTERPRISE_ETHERNET_ORDER_INTERFACE_TYPE_VALUES: set[EnterpriseEthernetOrderInterfaceType] = { '1000Base-LX (Fibre)', '1000Base-T (Copper)', '10GBase-LR (Fibre)',  }

def check_enterprise_ethernet_order_interface_type(value: str) -> EnterpriseEthernetOrderInterfaceType:
    if value in ENTERPRISE_ETHERNET_ORDER_INTERFACE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ENTERPRISE_ETHERNET_ORDER_INTERFACE_TYPE_VALUES!r}")
