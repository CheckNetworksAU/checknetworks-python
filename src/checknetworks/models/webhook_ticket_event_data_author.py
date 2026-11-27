from typing import Literal

WebhookTicketEventDataAuthor = Literal['api', 'customer', 'support']

WEBHOOK_TICKET_EVENT_DATA_AUTHOR_VALUES: set[WebhookTicketEventDataAuthor] = { 'api', 'customer', 'support',  }

def check_webhook_ticket_event_data_author(value: str) -> WebhookTicketEventDataAuthor:
    if value in WEBHOOK_TICKET_EVENT_DATA_AUTHOR_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_TICKET_EVENT_DATA_AUTHOR_VALUES!r}")
