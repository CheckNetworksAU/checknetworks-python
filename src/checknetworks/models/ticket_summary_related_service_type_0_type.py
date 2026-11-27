from typing import Literal

TicketSummaryRelatedServiceType0Type = Literal['data', 'invoice', 'number', 'trunk']

TICKET_SUMMARY_RELATED_SERVICE_TYPE_0_TYPE_VALUES: set[TicketSummaryRelatedServiceType0Type] = { 'data', 'invoice', 'number', 'trunk',  }

def check_ticket_summary_related_service_type_0_type(value: str) -> TicketSummaryRelatedServiceType0Type:
    if value in TICKET_SUMMARY_RELATED_SERVICE_TYPE_0_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TICKET_SUMMARY_RELATED_SERVICE_TYPE_0_TYPE_VALUES!r}")
