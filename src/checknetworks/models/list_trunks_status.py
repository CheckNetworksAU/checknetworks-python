from typing import Literal

ListTrunksStatus = Literal['active', 'cancelled', 'suspended']

LIST_TRUNKS_STATUS_VALUES: set[ListTrunksStatus] = { 'active', 'cancelled', 'suspended',  }

def check_list_trunks_status(value: str) -> ListTrunksStatus:
    if value in LIST_TRUNKS_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_TRUNKS_STATUS_VALUES!r}")
