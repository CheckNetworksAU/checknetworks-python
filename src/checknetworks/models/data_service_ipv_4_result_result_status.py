from typing import Literal

DataServiceIpv4ResultResultStatus = Literal['changed', 'pending', 'unchanged']

DATA_SERVICE_IPV_4_RESULT_RESULT_STATUS_VALUES: set[DataServiceIpv4ResultResultStatus] = { 'changed', 'pending', 'unchanged',  }

def check_data_service_ipv_4_result_result_status(value: str) -> DataServiceIpv4ResultResultStatus:
    if value in DATA_SERVICE_IPV_4_RESULT_RESULT_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_SERVICE_IPV_4_RESULT_RESULT_STATUS_VALUES!r}")
