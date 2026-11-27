from typing import Literal

GetTicketsSort = Literal['-createdAt', '-lastActivityAt', '-priority', '-reference', '-status', 'createdAt', 'lastActivityAt', 'priority', 'reference', 'status']

GET_TICKETS_SORT_VALUES: set[GetTicketsSort] = { '-createdAt', '-lastActivityAt', '-priority', '-reference', '-status', 'createdAt', 'lastActivityAt', 'priority', 'reference', 'status',  }

def check_get_tickets_sort(value: str) -> GetTicketsSort:
    if value in GET_TICKETS_SORT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_TICKETS_SORT_VALUES!r}")
