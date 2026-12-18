from typing import Literal

WebhookServiceChangedEventDataChangedBy = Literal['api', 'staff', 'wholesale']

WEBHOOK_SERVICE_CHANGED_EVENT_DATA_CHANGED_BY_VALUES: set[WebhookServiceChangedEventDataChangedBy] = { 'api', 'staff', 'wholesale',  }

def check_webhook_service_changed_event_data_changed_by(value: str) -> WebhookServiceChangedEventDataChangedBy:
    if value in WEBHOOK_SERVICE_CHANGED_EVENT_DATA_CHANGED_BY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_SERVICE_CHANGED_EVENT_DATA_CHANGED_BY_VALUES!r}")
