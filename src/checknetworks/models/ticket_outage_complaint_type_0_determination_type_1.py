from typing import Literal

TicketOutageComplaintType0DeterminationType1 = Literal['natural_disaster_exempt', 'network_outage_complaint', 'ordinary_complaint']

TICKET_OUTAGE_COMPLAINT_TYPE_0_DETERMINATION_TYPE_1_VALUES: set[TicketOutageComplaintType0DeterminationType1] = { 'natural_disaster_exempt', 'network_outage_complaint', 'ordinary_complaint',  }

def check_ticket_outage_complaint_type_0_determination_type_1(value: str) -> TicketOutageComplaintType0DeterminationType1:
    if value in TICKET_OUTAGE_COMPLAINT_TYPE_0_DETERMINATION_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TICKET_OUTAGE_COMPLAINT_TYPE_0_DETERMINATION_TYPE_1_VALUES!r}")
