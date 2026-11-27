from typing import Literal

ListWatchesStatusItem = Literal['active', 'all', 'disabled']

LIST_WATCHES_STATUS_ITEM_VALUES: set[ListWatchesStatusItem] = { 'active', 'all', 'disabled',  }

def check_list_watches_status_item(value: str) -> ListWatchesStatusItem:
    if value in LIST_WATCHES_STATUS_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_WATCHES_STATUS_ITEM_VALUES!r}")
