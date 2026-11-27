from typing import Literal

DataRadiusNotOnOurRadiusSource = Literal['handoff']

DATA_RADIUS_NOT_ON_OUR_RADIUS_SOURCE_VALUES: set[DataRadiusNotOnOurRadiusSource] = { 'handoff',  }

def check_data_radius_not_on_our_radius_source(value: str) -> DataRadiusNotOnOurRadiusSource:
    if value in DATA_RADIUS_NOT_ON_OUR_RADIUS_SOURCE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_RADIUS_NOT_ON_OUR_RADIUS_SOURCE_VALUES!r}")
