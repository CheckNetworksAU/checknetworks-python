from typing import Literal

GetOutagesStatusItem = Literal['all', 'open', 'resolved']

GET_OUTAGES_STATUS_ITEM_VALUES: set[GetOutagesStatusItem] = { 'all', 'open', 'resolved',  }

def check_get_outages_status_item(value: str) -> GetOutagesStatusItem:
    if value in GET_OUTAGES_STATUS_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_OUTAGES_STATUS_ITEM_VALUES!r}")
