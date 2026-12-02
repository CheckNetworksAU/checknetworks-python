from typing import Literal

GetEnterpriseEthernetPriceResponse200ResultClassOfService = Literal['High', 'Low']

GET_ENTERPRISE_ETHERNET_PRICE_RESPONSE_200_RESULT_CLASS_OF_SERVICE_VALUES: set[GetEnterpriseEthernetPriceResponse200ResultClassOfService] = { 'High', 'Low',  }

def check_get_enterprise_ethernet_price_response_200_result_class_of_service(value: str) -> GetEnterpriseEthernetPriceResponse200ResultClassOfService:
    if value in GET_ENTERPRISE_ETHERNET_PRICE_RESPONSE_200_RESULT_CLASS_OF_SERVICE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ENTERPRISE_ETHERNET_PRICE_RESPONSE_200_RESULT_CLASS_OF_SERVICE_VALUES!r}")
