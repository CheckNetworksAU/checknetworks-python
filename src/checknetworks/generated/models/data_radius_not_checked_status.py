from typing import Literal

DataRadiusNotCheckedStatus = Literal['NotChecked']

DATA_RADIUS_NOT_CHECKED_STATUS_VALUES: set[DataRadiusNotCheckedStatus] = { 'NotChecked',  }

def check_data_radius_not_checked_status(value: str) -> DataRadiusNotCheckedStatus:
    if value in DATA_RADIUS_NOT_CHECKED_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_RADIUS_NOT_CHECKED_STATUS_VALUES!r}")
