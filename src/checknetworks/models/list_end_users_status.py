from typing import Literal

ListEndUsersStatus = Literal['active', 'all', 'archived', 'suspended']

LIST_END_USERS_STATUS_VALUES: set[ListEndUsersStatus] = { 'active', 'all', 'archived', 'suspended',  }

def check_list_end_users_status(value: str) -> ListEndUsersStatus:
    if value in LIST_END_USERS_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_END_USERS_STATUS_VALUES!r}")
