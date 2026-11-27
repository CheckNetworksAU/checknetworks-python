from typing import Literal

ListAccountNoticesStatus = Literal['bounced', 'delivered', 'failed', 'queued', 'sent', 'suppressed']

LIST_ACCOUNT_NOTICES_STATUS_VALUES: set[ListAccountNoticesStatus] = { 'bounced', 'delivered', 'failed', 'queued', 'sent', 'suppressed',  }

def check_list_account_notices_status(value: str) -> ListAccountNoticesStatus:
    if value in LIST_ACCOUNT_NOTICES_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_ACCOUNT_NOTICES_STATUS_VALUES!r}")
