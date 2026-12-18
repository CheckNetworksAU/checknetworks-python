from typing import Literal

WebhookDataServiceAuthEventDataNetwork = Literal['nbn', 'opticomm']

WEBHOOK_DATA_SERVICE_AUTH_EVENT_DATA_NETWORK_VALUES: set[WebhookDataServiceAuthEventDataNetwork] = { 'nbn', 'opticomm',  }

def check_webhook_data_service_auth_event_data_network(value: str) -> WebhookDataServiceAuthEventDataNetwork:
    if value in WEBHOOK_DATA_SERVICE_AUTH_EVENT_DATA_NETWORK_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_DATA_SERVICE_AUTH_EVENT_DATA_NETWORK_VALUES!r}")
