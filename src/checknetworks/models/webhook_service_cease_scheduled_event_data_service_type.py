from typing import Literal

WebhookServiceCeaseScheduledEventDataServiceType = Literal['data']

WEBHOOK_SERVICE_CEASE_SCHEDULED_EVENT_DATA_SERVICE_TYPE_VALUES: set[WebhookServiceCeaseScheduledEventDataServiceType] = { 'data',  }

def check_webhook_service_cease_scheduled_event_data_service_type(value: str) -> WebhookServiceCeaseScheduledEventDataServiceType:
    if value in WEBHOOK_SERVICE_CEASE_SCHEDULED_EVENT_DATA_SERVICE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_SERVICE_CEASE_SCHEDULED_EVENT_DATA_SERVICE_TYPE_VALUES!r}")
