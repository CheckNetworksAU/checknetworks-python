from typing import Literal

DataRadiusNotCheckedSource = Literal['opticomm']

DATA_RADIUS_NOT_CHECKED_SOURCE_VALUES: set[DataRadiusNotCheckedSource] = { 'opticomm',  }

def check_data_radius_not_checked_source(value: str) -> DataRadiusNotCheckedSource:
    if value in DATA_RADIUS_NOT_CHECKED_SOURCE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_RADIUS_NOT_CHECKED_SOURCE_VALUES!r}")
