from typing import Literal

TicketSummaryResolveBlockedReasonType0Code = Literal['ticket_not_open']

TICKET_SUMMARY_RESOLVE_BLOCKED_REASON_TYPE_0_CODE_VALUES: set[TicketSummaryResolveBlockedReasonType0Code] = { 'ticket_not_open',  }

def check_ticket_summary_resolve_blocked_reason_type_0_code(value: str) -> TicketSummaryResolveBlockedReasonType0Code:
    if value in TICKET_SUMMARY_RESOLVE_BLOCKED_REASON_TYPE_0_CODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TICKET_SUMMARY_RESOLVE_BLOCKED_REASON_TYPE_0_CODE_VALUES!r}")
