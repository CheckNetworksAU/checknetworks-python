from typing import Literal

ListCdrsPeriod = Literal['unbilled']

LIST_CDRS_PERIOD_VALUES: set[ListCdrsPeriod] = { 'unbilled',  }

def check_list_cdrs_period(value: str) -> ListCdrsPeriod:
    if value in LIST_CDRS_PERIOD_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_CDRS_PERIOD_VALUES!r}")
