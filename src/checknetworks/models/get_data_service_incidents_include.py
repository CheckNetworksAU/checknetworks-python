from typing import Literal

GetDataServiceIncidentsInclude = Literal['resolved']

GET_DATA_SERVICE_INCIDENTS_INCLUDE_VALUES: set[GetDataServiceIncidentsInclude] = { 'resolved',  }

def check_get_data_service_incidents_include(value: str) -> GetDataServiceIncidentsInclude:
    if value in GET_DATA_SERVICE_INCIDENTS_INCLUDE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_DATA_SERVICE_INCIDENTS_INCLUDE_VALUES!r}")
