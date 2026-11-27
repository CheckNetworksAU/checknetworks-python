from typing import Literal

GetDataRadiusUsersSort = Literal['-createdAt', '-username', 'createdAt', 'username']

GET_DATA_RADIUS_USERS_SORT_VALUES: set[GetDataRadiusUsersSort] = { '-createdAt', '-username', 'createdAt', 'username',  }

def check_get_data_radius_users_sort(value: str) -> GetDataRadiusUsersSort:
    if value in GET_DATA_RADIUS_USERS_SORT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_DATA_RADIUS_USERS_SORT_VALUES!r}")
