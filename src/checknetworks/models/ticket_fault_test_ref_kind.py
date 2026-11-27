from typing import Literal

TicketFaultTestRefKind = Literal['healthCheck', 'test']

TICKET_FAULT_TEST_REF_KIND_VALUES: set[TicketFaultTestRefKind] = { 'healthCheck', 'test',  }

def check_ticket_fault_test_ref_kind(value: str) -> TicketFaultTestRefKind:
    if value in TICKET_FAULT_TEST_REF_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TICKET_FAULT_TEST_REF_KIND_VALUES!r}")
