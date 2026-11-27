from typing import Literal

GetTicketsStatusItem = Literal['closed', 'open', 'pending', 'resolved']

GET_TICKETS_STATUS_ITEM_VALUES: set[GetTicketsStatusItem] = { 'closed', 'open', 'pending', 'resolved',  }

def check_get_tickets_status_item(value: str) -> GetTicketsStatusItem:
    if value in GET_TICKETS_STATUS_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_TICKETS_STATUS_ITEM_VALUES!r}")
