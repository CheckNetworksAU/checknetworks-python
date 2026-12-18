from typing import Literal

DataServiceIpv4RequestType = Literal['dynamic', 'static']

DATA_SERVICE_IPV_4_REQUEST_TYPE_VALUES: set[DataServiceIpv4RequestType] = { 'dynamic', 'static',  }

def check_data_service_ipv_4_request_type(value: str) -> DataServiceIpv4RequestType:
    if value in DATA_SERVICE_IPV_4_REQUEST_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_SERVICE_IPV_4_REQUEST_TYPE_VALUES!r}")
