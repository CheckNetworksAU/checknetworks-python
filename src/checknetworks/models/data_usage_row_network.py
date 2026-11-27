from typing import Literal

DataUsageRowNetwork = Literal['nbn', 'opticomm']

DATA_USAGE_ROW_NETWORK_VALUES: set[DataUsageRowNetwork] = { 'nbn', 'opticomm',  }

def check_data_usage_row_network(value: str) -> DataUsageRowNetwork:
    if value in DATA_USAGE_ROW_NETWORK_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_USAGE_ROW_NETWORK_VALUES!r}")
