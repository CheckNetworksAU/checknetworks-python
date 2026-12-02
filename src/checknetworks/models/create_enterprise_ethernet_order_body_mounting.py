from typing import Literal

CreateEnterpriseEthernetOrderBodyMounting = Literal['Rack', 'Wall']

CREATE_ENTERPRISE_ETHERNET_ORDER_BODY_MOUNTING_VALUES: set[CreateEnterpriseEthernetOrderBodyMounting] = { 'Rack', 'Wall',  }

def check_create_enterprise_ethernet_order_body_mounting(value: str) -> CreateEnterpriseEthernetOrderBodyMounting:
    if value in CREATE_ENTERPRISE_ETHERNET_ORDER_BODY_MOUNTING_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_ENTERPRISE_ETHERNET_ORDER_BODY_MOUNTING_VALUES!r}")
