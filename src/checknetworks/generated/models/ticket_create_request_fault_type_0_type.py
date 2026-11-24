from typing import Literal

TicketCreateRequestFaultType0Type = Literal['callQuality', 'dropouts', 'hardware', 'noCalls', 'noConnection', 'noDialTone', 'noInternational', 'noService', 'nuisanceCalls', 'other', 'speed']

TICKET_CREATE_REQUEST_FAULT_TYPE_0_TYPE_VALUES: set[TicketCreateRequestFaultType0Type] = { 'callQuality', 'dropouts', 'hardware', 'noCalls', 'noConnection', 'noDialTone', 'noInternational', 'noService', 'nuisanceCalls', 'other', 'speed',  }

def check_ticket_create_request_fault_type_0_type(value: str) -> TicketCreateRequestFaultType0Type:
    if value in TICKET_CREATE_REQUEST_FAULT_TYPE_0_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TICKET_CREATE_REQUEST_FAULT_TYPE_0_TYPE_VALUES!r}")
