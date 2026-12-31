from typing import Literal

DataServiceRoutedPrefixStatus = Literal['active', 'declined', 'pending']

DATA_SERVICE_ROUTED_PREFIX_STATUS_VALUES: set[DataServiceRoutedPrefixStatus] = { 'active', 'declined', 'pending',  }

def check_data_service_routed_prefix_status(value: str) -> DataServiceRoutedPrefixStatus:
    if value in DATA_SERVICE_ROUTED_PREFIX_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_SERVICE_ROUTED_PREFIX_STATUS_VALUES!r}")
