from typing import Literal

WebhookQuoteEventEventType = Literal['quote.actionRequired', 'quote.closed', 'quote.completed']

WEBHOOK_QUOTE_EVENT_EVENT_TYPE_VALUES: set[WebhookQuoteEventEventType] = { 'quote.actionRequired', 'quote.closed', 'quote.completed',  }

def check_webhook_quote_event_event_type(value: str) -> WebhookQuoteEventEventType:
    if value in WEBHOOK_QUOTE_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_QUOTE_EVENT_EVENT_TYPE_VALUES!r}")
