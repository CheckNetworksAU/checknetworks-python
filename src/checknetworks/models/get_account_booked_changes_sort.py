from typing import Literal

GetAccountBookedChangesSort = Literal['-bookedAt', '-effectiveOn', 'bookedAt', 'effectiveOn']

GET_ACCOUNT_BOOKED_CHANGES_SORT_VALUES: set[GetAccountBookedChangesSort] = { '-bookedAt', '-effectiveOn', 'bookedAt', 'effectiveOn',  }

def check_get_account_booked_changes_sort(value: str) -> GetAccountBookedChangesSort:
    if value in GET_ACCOUNT_BOOKED_CHANGES_SORT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ACCOUNT_BOOKED_CHANGES_SORT_VALUES!r}")
