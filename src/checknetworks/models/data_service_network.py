from typing import Literal

DataServiceNetwork = Literal['nbn', 'opticomm']

DATA_SERVICE_NETWORK_VALUES: set[DataServiceNetwork] = { 'nbn', 'opticomm',  }

def check_data_service_network(value: str) -> DataServiceNetwork:
    if value in DATA_SERVICE_NETWORK_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_SERVICE_NETWORK_VALUES!r}")
