from typing import Literal

WebhookServiceEventDataServiceType = Literal['colocation', 'data', 'transit', 'voice']

WEBHOOK_SERVICE_EVENT_DATA_SERVICE_TYPE_VALUES: set[WebhookServiceEventDataServiceType] = { 'colocation', 'data', 'transit', 'voice',  }

def check_webhook_service_event_data_service_type(value: str) -> WebhookServiceEventDataServiceType:
    if value in WEBHOOK_SERVICE_EVENT_DATA_SERVICE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_SERVICE_EVENT_DATA_SERVICE_TYPE_VALUES!r}")
