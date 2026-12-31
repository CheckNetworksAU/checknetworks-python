from typing import Literal

ListEndUserHardshipCasesStatus = Literal['active', 'cancelled', 'completed', 'declined', 'offered', 'proposed']

LIST_END_USER_HARDSHIP_CASES_STATUS_VALUES: set[ListEndUserHardshipCasesStatus] = { 'active', 'cancelled', 'completed', 'declined', 'offered', 'proposed',  }

def check_list_end_user_hardship_cases_status(value: str) -> ListEndUserHardshipCasesStatus:
    if value in LIST_END_USER_HARDSHIP_CASES_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_END_USER_HARDSHIP_CASES_STATUS_VALUES!r}")
