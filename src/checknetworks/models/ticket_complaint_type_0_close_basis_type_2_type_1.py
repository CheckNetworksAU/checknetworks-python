from typing import Literal

TicketComplaintType0CloseBasisType2Type1 = Literal['consent', 'no_further_action', 'unable_to_contact']

TICKET_COMPLAINT_TYPE_0_CLOSE_BASIS_TYPE_2_TYPE_1_VALUES: set[TicketComplaintType0CloseBasisType2Type1] = { 'consent', 'no_further_action', 'unable_to_contact',  }

def check_ticket_complaint_type_0_close_basis_type_2_type_1(value: str) -> TicketComplaintType0CloseBasisType2Type1:
    if value in TICKET_COMPLAINT_TYPE_0_CLOSE_BASIS_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TICKET_COMPLAINT_TYPE_0_CLOSE_BASIS_TYPE_2_TYPE_1_VALUES!r}")
