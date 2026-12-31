from typing import Literal

ListBrandsStatusItem = Literal['awaiting_approval', 'closed', 'live', 'setting_up']

LIST_BRANDS_STATUS_ITEM_VALUES: set[ListBrandsStatusItem] = { 'awaiting_approval', 'closed', 'live', 'setting_up',  }

def check_list_brands_status_item(value: str) -> ListBrandsStatusItem:
    if value in LIST_BRANDS_STATUS_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_BRANDS_STATUS_ITEM_VALUES!r}")
