from typing import Literal

GetEnterpriseEthernetPriceClassOfService = Literal['High', 'Low']

GET_ENTERPRISE_ETHERNET_PRICE_CLASS_OF_SERVICE_VALUES: set[GetEnterpriseEthernetPriceClassOfService] = { 'High', 'Low',  }

def check_get_enterprise_ethernet_price_class_of_service(value: str) -> GetEnterpriseEthernetPriceClassOfService:
    if value in GET_ENTERPRISE_ETHERNET_PRICE_CLASS_OF_SERVICE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ENTERPRISE_ETHERNET_PRICE_CLASS_OF_SERVICE_VALUES!r}")
