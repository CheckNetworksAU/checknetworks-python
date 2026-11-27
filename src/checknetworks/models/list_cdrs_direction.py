from typing import Literal

ListCdrsDirection = Literal['inbound', 'internal', 'outbound']

LIST_CDRS_DIRECTION_VALUES: set[ListCdrsDirection] = { 'inbound', 'internal', 'outbound',  }

def check_list_cdrs_direction(value: str) -> ListCdrsDirection:
    if value in LIST_CDRS_DIRECTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_CDRS_DIRECTION_VALUES!r}")
