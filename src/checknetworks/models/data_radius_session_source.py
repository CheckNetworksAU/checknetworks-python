from typing import Literal

DataRadiusSessionSource = Literal['checknetworks', 'opticomm']

DATA_RADIUS_SESSION_SOURCE_VALUES: set[DataRadiusSessionSource] = { 'checknetworks', 'opticomm',  }

def check_data_radius_session_source(value: str) -> DataRadiusSessionSource:
    if value in DATA_RADIUS_SESSION_SOURCE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_RADIUS_SESSION_SOURCE_VALUES!r}")
