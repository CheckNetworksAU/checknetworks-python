from typing import Literal

CreateEnterpriseEthernetOrderBodyInterfaceType = Literal['1000Base-LX (Fibre)', '1000Base-T (Copper)', '10GBase-LR (Fibre)']

CREATE_ENTERPRISE_ETHERNET_ORDER_BODY_INTERFACE_TYPE_VALUES: set[CreateEnterpriseEthernetOrderBodyInterfaceType] = { '1000Base-LX (Fibre)', '1000Base-T (Copper)', '10GBase-LR (Fibre)',  }

def check_create_enterprise_ethernet_order_body_interface_type(value: str) -> CreateEnterpriseEthernetOrderBodyInterfaceType:
    if value in CREATE_ENTERPRISE_ETHERNET_ORDER_BODY_INTERFACE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_ENTERPRISE_ETHERNET_ORDER_BODY_INTERFACE_TYPE_VALUES!r}")
