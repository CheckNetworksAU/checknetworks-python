from typing import Literal

ListEndUserDisputesStatus = Literal['all', 'open', 'resolved']

LIST_END_USER_DISPUTES_STATUS_VALUES: set[ListEndUserDisputesStatus] = { 'all', 'open', 'resolved',  }

def check_list_end_user_disputes_status(value: str) -> ListEndUserDisputesStatus:
    if value in LIST_END_USER_DISPUTES_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_END_USER_DISPUTES_STATUS_VALUES!r}")
