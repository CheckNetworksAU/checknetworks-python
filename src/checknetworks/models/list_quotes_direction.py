from typing import Literal

ListQuotesDirection = Literal['asc', 'desc']

LIST_QUOTES_DIRECTION_VALUES: set[ListQuotesDirection] = { 'asc', 'desc',  }

def check_list_quotes_direction(value: str) -> ListQuotesDirection:
    if value in LIST_QUOTES_DIRECTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_QUOTES_DIRECTION_VALUES!r}")
