from typing import Literal

WebhookTicketEventDataStatus = Literal['closed', 'open', 'pending', 'resolved']

WEBHOOK_TICKET_EVENT_DATA_STATUS_VALUES: set[WebhookTicketEventDataStatus] = { 'closed', 'open', 'pending', 'resolved',  }

def check_webhook_ticket_event_data_status(value: str) -> WebhookTicketEventDataStatus:
    if value in WEBHOOK_TICKET_EVENT_DATA_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_TICKET_EVENT_DATA_STATUS_VALUES!r}")
