from typing import Literal

TicketCreateRequestRelatedServiceType0Type = Literal['data', 'invoice', 'number', 'trunk']

TICKET_CREATE_REQUEST_RELATED_SERVICE_TYPE_0_TYPE_VALUES: set[TicketCreateRequestRelatedServiceType0Type] = { 'data', 'invoice', 'number', 'trunk',  }

def check_ticket_create_request_related_service_type_0_type(value: str) -> TicketCreateRequestRelatedServiceType0Type:
    if value in TICKET_CREATE_REQUEST_RELATED_SERVICE_TYPE_0_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TICKET_CREATE_REQUEST_RELATED_SERVICE_TYPE_0_TYPE_VALUES!r}")
