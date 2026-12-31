from typing import Literal

DataServiceRoutedPrefixPrefixLength = Literal[27, 28, 29, 30, 32]

DATA_SERVICE_ROUTED_PREFIX_PREFIX_LENGTH_VALUES: set[DataServiceRoutedPrefixPrefixLength] = { 27, 28, 29, 30, 32,  }

def check_data_service_routed_prefix_prefix_length(value: int) -> DataServiceRoutedPrefixPrefixLength:
    if value in DATA_SERVICE_ROUTED_PREFIX_PREFIX_LENGTH_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_SERVICE_ROUTED_PREFIX_PREFIX_LENGTH_VALUES!r}")
