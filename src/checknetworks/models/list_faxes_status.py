from typing import Literal

ListFaxesStatus = Literal['delivered', 'dialing', 'emailed', 'failed', 'pending', 'received', 'rendering', 'sending', 'sent']

LIST_FAXES_STATUS_VALUES: set[ListFaxesStatus] = { 'delivered', 'dialing', 'emailed', 'failed', 'pending', 'received', 'rendering', 'sending', 'sent',  }

def check_list_faxes_status(value: str) -> ListFaxesStatus:
    if value in LIST_FAXES_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_FAXES_STATUS_VALUES!r}")
