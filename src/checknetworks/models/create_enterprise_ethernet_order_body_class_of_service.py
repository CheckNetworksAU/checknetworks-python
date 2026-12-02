from typing import Literal

CreateEnterpriseEthernetOrderBodyClassOfService = Literal['High', 'Low']

CREATE_ENTERPRISE_ETHERNET_ORDER_BODY_CLASS_OF_SERVICE_VALUES: set[CreateEnterpriseEthernetOrderBodyClassOfService] = { 'High', 'Low',  }

def check_create_enterprise_ethernet_order_body_class_of_service(value: str) -> CreateEnterpriseEthernetOrderBodyClassOfService:
    if value in CREATE_ENTERPRISE_ETHERNET_ORDER_BODY_CLASS_OF_SERVICE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_ENTERPRISE_ETHERNET_ORDER_BODY_CLASS_OF_SERVICE_VALUES!r}")
