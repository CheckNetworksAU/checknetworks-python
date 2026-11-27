from typing import Literal

TicketFaultType0ServiceKind = Literal['data', 'voice']

TICKET_FAULT_TYPE_0_SERVICE_KIND_VALUES: set[TicketFaultType0ServiceKind] = { 'data', 'voice',  }

def check_ticket_fault_type_0_service_kind(value: str) -> TicketFaultType0ServiceKind:
    if value in TICKET_FAULT_TYPE_0_SERVICE_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TICKET_FAULT_TYPE_0_SERVICE_KIND_VALUES!r}")
