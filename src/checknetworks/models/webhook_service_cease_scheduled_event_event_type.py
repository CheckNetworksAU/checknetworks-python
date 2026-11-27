from typing import Literal

WebhookServiceCeaseScheduledEventEventType = Literal['service.ceaseScheduled']

WEBHOOK_SERVICE_CEASE_SCHEDULED_EVENT_EVENT_TYPE_VALUES: set[WebhookServiceCeaseScheduledEventEventType] = { 'service.ceaseScheduled',  }

def check_webhook_service_cease_scheduled_event_event_type(value: str) -> WebhookServiceCeaseScheduledEventEventType:
    if value in WEBHOOK_SERVICE_CEASE_SCHEDULED_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_SERVICE_CEASE_SCHEDULED_EVENT_EVENT_TYPE_VALUES!r}")
