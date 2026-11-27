from typing import Literal

DataRadiusNotOnOurRadiusStatus = Literal['NotOnOurRadius']

DATA_RADIUS_NOT_ON_OUR_RADIUS_STATUS_VALUES: set[DataRadiusNotOnOurRadiusStatus] = { 'NotOnOurRadius',  }

def check_data_radius_not_on_our_radius_status(value: str) -> DataRadiusNotOnOurRadiusStatus:
    if value in DATA_RADIUS_NOT_ON_OUR_RADIUS_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_RADIUS_NOT_ON_OUR_RADIUS_STATUS_VALUES!r}")
