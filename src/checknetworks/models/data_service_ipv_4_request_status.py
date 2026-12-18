from typing import Literal

DataServiceIpv4RequestStatus = Literal['approved', 'declined', 'pending', 'withdrawn']

DATA_SERVICE_IPV_4_REQUEST_STATUS_VALUES: set[DataServiceIpv4RequestStatus] = { 'approved', 'declined', 'pending', 'withdrawn',  }

def check_data_service_ipv_4_request_status(value: str) -> DataServiceIpv4RequestStatus:
    if value in DATA_SERVICE_IPV_4_REQUEST_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_SERVICE_IPV_4_REQUEST_STATUS_VALUES!r}")
