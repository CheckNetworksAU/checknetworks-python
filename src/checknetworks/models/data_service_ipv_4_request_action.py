from typing import Literal

DataServiceIpv4RequestAction = Literal['add', 'remove']

DATA_SERVICE_IPV_4_REQUEST_ACTION_VALUES: set[DataServiceIpv4RequestAction] = { 'add', 'remove',  }

def check_data_service_ipv_4_request_action(value: str) -> DataServiceIpv4RequestAction:
    if value in DATA_SERVICE_IPV_4_REQUEST_ACTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_SERVICE_IPV_4_REQUEST_ACTION_VALUES!r}")
