from typing import Literal

WebhookServiceChangedEventEventType = Literal['service.changed']

WEBHOOK_SERVICE_CHANGED_EVENT_EVENT_TYPE_VALUES: set[WebhookServiceChangedEventEventType] = { 'service.changed',  }

def check_webhook_service_changed_event_event_type(value: str) -> WebhookServiceChangedEventEventType:
    if value in WEBHOOK_SERVICE_CHANGED_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_SERVICE_CHANGED_EVENT_EVENT_TYPE_VALUES!r}")
