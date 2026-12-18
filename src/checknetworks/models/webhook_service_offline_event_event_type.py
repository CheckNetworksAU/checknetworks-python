from typing import Literal

WebhookServiceOfflineEventEventType = Literal['service.offline', 'service.online']

WEBHOOK_SERVICE_OFFLINE_EVENT_EVENT_TYPE_VALUES: set[WebhookServiceOfflineEventEventType] = { 'service.offline', 'service.online',  }

def check_webhook_service_offline_event_event_type(value: str) -> WebhookServiceOfflineEventEventType:
    if value in WEBHOOK_SERVICE_OFFLINE_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_SERVICE_OFFLINE_EVENT_EVENT_TYPE_VALUES!r}")
