from typing import Literal

GetTicketsIsComplaint = Literal['false', 'true']

GET_TICKETS_IS_COMPLAINT_VALUES: set[GetTicketsIsComplaint] = { 'false', 'true',  }

def check_get_tickets_is_complaint(value: str) -> GetTicketsIsComplaint:
    if value in GET_TICKETS_IS_COMPLAINT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_TICKETS_IS_COMPLAINT_VALUES!r}")
