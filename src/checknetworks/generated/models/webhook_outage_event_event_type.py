from typing import Literal

WebhookOutageEventEventType = Literal['outage.closed', 'outage.opened', 'outage.updated']

WEBHOOK_OUTAGE_EVENT_EVENT_TYPE_VALUES: set[WebhookOutageEventEventType] = { 'outage.closed', 'outage.opened', 'outage.updated',  }

def check_webhook_outage_event_event_type(value: str) -> WebhookOutageEventEventType:
    if value in WEBHOOK_OUTAGE_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_OUTAGE_EVENT_EVENT_TYPE_VALUES!r}")
