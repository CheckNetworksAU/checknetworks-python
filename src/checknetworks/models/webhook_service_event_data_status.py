from typing import Literal

WebhookServiceEventDataStatus = Literal['Active', 'Cancelled', 'InProgress', 'Live', 'Suspended']

WEBHOOK_SERVICE_EVENT_DATA_STATUS_VALUES: set[WebhookServiceEventDataStatus] = { 'Active', 'Cancelled', 'InProgress', 'Live', 'Suspended',  }

def check_webhook_service_event_data_status(value: str) -> WebhookServiceEventDataStatus:
    if value in WEBHOOK_SERVICE_EVENT_DATA_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_SERVICE_EVENT_DATA_STATUS_VALUES!r}")
