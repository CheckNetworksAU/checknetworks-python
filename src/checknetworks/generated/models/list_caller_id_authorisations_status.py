from typing import Literal

ListCallerIdAuthorisationsStatus = Literal['approved', 'cancelled', 'pending', 'rejected']

LIST_CALLER_ID_AUTHORISATIONS_STATUS_VALUES: set[ListCallerIdAuthorisationsStatus] = { 'approved', 'cancelled', 'pending', 'rejected',  }

def check_list_caller_id_authorisations_status(value: str) -> ListCallerIdAuthorisationsStatus:
    if value in LIST_CALLER_ID_AUTHORISATIONS_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_CALLER_ID_AUTHORISATIONS_STATUS_VALUES!r}")
