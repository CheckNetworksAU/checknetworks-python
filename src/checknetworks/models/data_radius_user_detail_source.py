from typing import Literal

DataRadiusUserDetailSource = Literal['carrier', 'checknetworks', 'handoff', 'kinetix']

DATA_RADIUS_USER_DETAIL_SOURCE_VALUES: set[DataRadiusUserDetailSource] = { 'carrier', 'checknetworks', 'handoff', 'kinetix',  }

def check_data_radius_user_detail_source(value: str) -> DataRadiusUserDetailSource:
    if value in DATA_RADIUS_USER_DETAIL_SOURCE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_RADIUS_USER_DETAIL_SOURCE_VALUES!r}")
