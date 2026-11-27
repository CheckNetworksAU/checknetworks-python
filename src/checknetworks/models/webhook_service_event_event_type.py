from typing import Literal

WebhookServiceEventEventType = Literal['service.disconnected', 'service.provisioned', 'service.resumed', 'service.suspended']

WEBHOOK_SERVICE_EVENT_EVENT_TYPE_VALUES: set[WebhookServiceEventEventType] = { 'service.disconnected', 'service.provisioned', 'service.resumed', 'service.suspended',  }

def check_webhook_service_event_event_type(value: str) -> WebhookServiceEventEventType:
    if value in WEBHOOK_SERVICE_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_SERVICE_EVENT_EVENT_TYPE_VALUES!r}")
