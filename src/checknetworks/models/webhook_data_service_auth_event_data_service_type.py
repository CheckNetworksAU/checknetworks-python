from typing import Literal

WebhookDataServiceAuthEventDataServiceType = Literal['data']

WEBHOOK_DATA_SERVICE_AUTH_EVENT_DATA_SERVICE_TYPE_VALUES: set[WebhookDataServiceAuthEventDataServiceType] = { 'data',  }

def check_webhook_data_service_auth_event_data_service_type(value: str) -> WebhookDataServiceAuthEventDataServiceType:
    if value in WEBHOOK_DATA_SERVICE_AUTH_EVENT_DATA_SERVICE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_DATA_SERVICE_AUTH_EVENT_DATA_SERVICE_TYPE_VALUES!r}")
