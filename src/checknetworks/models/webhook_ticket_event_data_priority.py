from typing import Literal

WebhookTicketEventDataPriority = Literal['high', 'low', 'normal', 'urgent']

WEBHOOK_TICKET_EVENT_DATA_PRIORITY_VALUES: set[WebhookTicketEventDataPriority] = { 'high', 'low', 'normal', 'urgent',  }

def check_webhook_ticket_event_data_priority(value: str) -> WebhookTicketEventDataPriority:
    if value in WEBHOOK_TICKET_EVENT_DATA_PRIORITY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_TICKET_EVENT_DATA_PRIORITY_VALUES!r}")
