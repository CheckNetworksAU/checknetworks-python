from typing import Literal

WebhookDataServiceAuthEventEventType = Literal['data.service.authFailing', 'data.service.authRecovered']

WEBHOOK_DATA_SERVICE_AUTH_EVENT_EVENT_TYPE_VALUES: set[WebhookDataServiceAuthEventEventType] = { 'data.service.authFailing', 'data.service.authRecovered',  }

def check_webhook_data_service_auth_event_event_type(value: str) -> WebhookDataServiceAuthEventEventType:
    if value in WEBHOOK_DATA_SERVICE_AUTH_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_DATA_SERVICE_AUTH_EVENT_EVENT_TYPE_VALUES!r}")
