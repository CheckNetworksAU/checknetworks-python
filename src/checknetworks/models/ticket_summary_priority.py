from typing import Literal

TicketSummaryPriority = Literal['high', 'low', 'normal', 'urgent']

TICKET_SUMMARY_PRIORITY_VALUES: set[TicketSummaryPriority] = { 'high', 'low', 'normal', 'urgent',  }

def check_ticket_summary_priority(value: str) -> TicketSummaryPriority:
    if value in TICKET_SUMMARY_PRIORITY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TICKET_SUMMARY_PRIORITY_VALUES!r}")
