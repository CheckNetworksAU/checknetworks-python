from typing import Literal

WebhookServiceEventDataSource = Literal['carrier', 'staff', 'system', 'wholesaler']

WEBHOOK_SERVICE_EVENT_DATA_SOURCE_VALUES: set[WebhookServiceEventDataSource] = { 'carrier', 'staff', 'system', 'wholesaler',  }

def check_webhook_service_event_data_source(value: str) -> WebhookServiceEventDataSource:
    if value in WEBHOOK_SERVICE_EVENT_DATA_SOURCE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_SERVICE_EVENT_DATA_SOURCE_VALUES!r}")
