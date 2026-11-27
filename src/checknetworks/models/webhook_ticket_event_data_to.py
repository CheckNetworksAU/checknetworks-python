from typing import Literal

WebhookTicketEventDataTo = Literal['closed', 'open', 'pending', 'resolved']

WEBHOOK_TICKET_EVENT_DATA_TO_VALUES: set[WebhookTicketEventDataTo] = { 'closed', 'open', 'pending', 'resolved',  }

def check_webhook_ticket_event_data_to(value: str) -> WebhookTicketEventDataTo:
    if value in WEBHOOK_TICKET_EVENT_DATA_TO_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_TICKET_EVENT_DATA_TO_VALUES!r}")
