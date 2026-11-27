from typing import Literal

DataServiceQualificationNetwork = Literal['nbn', 'opticomm']

DATA_SERVICE_QUALIFICATION_NETWORK_VALUES: set[DataServiceQualificationNetwork] = { 'nbn', 'opticomm',  }

def check_data_service_qualification_network(value: str) -> DataServiceQualificationNetwork:
    if value in DATA_SERVICE_QUALIFICATION_NETWORK_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_SERVICE_QUALIFICATION_NETWORK_VALUES!r}")
