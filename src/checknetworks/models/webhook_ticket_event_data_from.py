from typing import Literal

WebhookTicketEventDataFrom = Literal['closed', 'open', 'pending', 'resolved']

WEBHOOK_TICKET_EVENT_DATA_FROM_VALUES: set[WebhookTicketEventDataFrom] = { 'closed', 'open', 'pending', 'resolved',  }

def check_webhook_ticket_event_data_from(value: str) -> WebhookTicketEventDataFrom:
    if value in WEBHOOK_TICKET_EVENT_DATA_FROM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_TICKET_EVENT_DATA_FROM_VALUES!r}")
