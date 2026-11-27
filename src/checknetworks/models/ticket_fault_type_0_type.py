from typing import Literal

TicketFaultType0Type = Literal['callQuality', 'dropouts', 'hardware', 'noCalls', 'noConnection', 'noDialTone', 'noInternational', 'noService', 'nuisanceCalls', 'other', 'speed']

TICKET_FAULT_TYPE_0_TYPE_VALUES: set[TicketFaultType0Type] = { 'callQuality', 'dropouts', 'hardware', 'noCalls', 'noConnection', 'noDialTone', 'noInternational', 'noService', 'nuisanceCalls', 'other', 'speed',  }

def check_ticket_fault_type_0_type(value: str) -> TicketFaultType0Type:
    if value in TICKET_FAULT_TYPE_0_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TICKET_FAULT_TYPE_0_TYPE_VALUES!r}")
