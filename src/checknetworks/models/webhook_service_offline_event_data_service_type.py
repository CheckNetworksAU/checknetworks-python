from typing import Literal

WebhookServiceOfflineEventDataServiceType = Literal['data']

WEBHOOK_SERVICE_OFFLINE_EVENT_DATA_SERVICE_TYPE_VALUES: set[WebhookServiceOfflineEventDataServiceType] = { 'data',  }

def check_webhook_service_offline_event_data_service_type(value: str) -> WebhookServiceOfflineEventDataServiceType:
    if value in WEBHOOK_SERVICE_OFFLINE_EVENT_DATA_SERVICE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_SERVICE_OFFLINE_EVENT_DATA_SERVICE_TYPE_VALUES!r}")
