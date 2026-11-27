from typing import Literal

WebhookNumberEventDataServiceType = Literal['voice']

WEBHOOK_NUMBER_EVENT_DATA_SERVICE_TYPE_VALUES: set[WebhookNumberEventDataServiceType] = { 'voice',  }

def check_webhook_number_event_data_service_type(value: str) -> WebhookNumberEventDataServiceType:
    if value in WEBHOOK_NUMBER_EVENT_DATA_SERVICE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_NUMBER_EVENT_DATA_SERVICE_TYPE_VALUES!r}")
