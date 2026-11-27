from typing import Literal

TicketSummaryStatus = Literal['closed', 'open', 'pending', 'resolved']

TICKET_SUMMARY_STATUS_VALUES: set[TicketSummaryStatus] = { 'closed', 'open', 'pending', 'resolved',  }

def check_ticket_summary_status(value: str) -> TicketSummaryStatus:
    if value in TICKET_SUMMARY_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TICKET_SUMMARY_STATUS_VALUES!r}")
