from typing import Literal

ListDegradationsStatusItem = Literal['all', 'open', 'resolved']

LIST_DEGRADATIONS_STATUS_ITEM_VALUES: set[ListDegradationsStatusItem] = { 'all', 'open', 'resolved',  }

def check_list_degradations_status_item(value: str) -> ListDegradationsStatusItem:
    if value in LIST_DEGRADATIONS_STATUS_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_DEGRADATIONS_STATUS_ITEM_VALUES!r}")
