from typing import Literal

GetDataProvisioningRequestsSort = Literal['-createdAt', 'createdAt']

GET_DATA_PROVISIONING_REQUESTS_SORT_VALUES: set[GetDataProvisioningRequestsSort] = { '-createdAt', 'createdAt',  }

def check_get_data_provisioning_requests_sort(value: str) -> GetDataProvisioningRequestsSort:
    if value in GET_DATA_PROVISIONING_REQUESTS_SORT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_DATA_PROVISIONING_REQUESTS_SORT_VALUES!r}")
