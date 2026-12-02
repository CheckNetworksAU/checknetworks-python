from typing import Literal

EnterpriseEthernetOrderClassOfService = Literal['High', 'Low']

ENTERPRISE_ETHERNET_ORDER_CLASS_OF_SERVICE_VALUES: set[EnterpriseEthernetOrderClassOfService] = { 'High', 'Low',  }

def check_enterprise_ethernet_order_class_of_service(value: str) -> EnterpriseEthernetOrderClassOfService:
    if value in ENTERPRISE_ETHERNET_ORDER_CLASS_OF_SERVICE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ENTERPRISE_ETHERNET_ORDER_CLASS_OF_SERVICE_VALUES!r}")
