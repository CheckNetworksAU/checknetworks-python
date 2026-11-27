from typing import Literal

GetOutagesTypeItem = Literal['planned', 'unplanned']

GET_OUTAGES_TYPE_ITEM_VALUES: set[GetOutagesTypeItem] = { 'planned', 'unplanned',  }

def check_get_outages_type_item(value: str) -> GetOutagesTypeItem:
    if value in GET_OUTAGES_TYPE_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_OUTAGES_TYPE_ITEM_VALUES!r}")
