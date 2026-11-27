from typing import Literal

ListAccountUsersSort = Literal['-createdAt', '-email', '-name', 'createdAt', 'email', 'name']

LIST_ACCOUNT_USERS_SORT_VALUES: set[ListAccountUsersSort] = { '-createdAt', '-email', '-name', 'createdAt', 'email', 'name',  }

def check_list_account_users_sort(value: str) -> ListAccountUsersSort:
    if value in LIST_ACCOUNT_USERS_SORT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_ACCOUNT_USERS_SORT_VALUES!r}")
