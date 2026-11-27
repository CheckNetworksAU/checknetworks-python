from typing import Literal

DataRadiusUserAuthentication = Literal['IPoE', 'PPPoE']

DATA_RADIUS_USER_AUTHENTICATION_VALUES: set[DataRadiusUserAuthentication] = { 'IPoE', 'PPPoE',  }

def check_data_radius_user_authentication(value: str) -> DataRadiusUserAuthentication:
    if value in DATA_RADIUS_USER_AUTHENTICATION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_RADIUS_USER_AUTHENTICATION_VALUES!r}")
