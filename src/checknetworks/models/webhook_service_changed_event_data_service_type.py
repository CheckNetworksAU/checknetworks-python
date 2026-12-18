from typing import Literal

WebhookServiceChangedEventDataServiceType = Literal['transit']

WEBHOOK_SERVICE_CHANGED_EVENT_DATA_SERVICE_TYPE_VALUES: set[WebhookServiceChangedEventDataServiceType] = { 'transit',  }

def check_webhook_service_changed_event_data_service_type(value: str) -> WebhookServiceChangedEventDataServiceType:
    if value in WEBHOOK_SERVICE_CHANGED_EVENT_DATA_SERVICE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_SERVICE_CHANGED_EVENT_DATA_SERVICE_TYPE_VALUES!r}")
