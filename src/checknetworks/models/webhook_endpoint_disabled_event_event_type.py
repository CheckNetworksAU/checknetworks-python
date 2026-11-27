from typing import Literal

WebhookEndpointDisabledEventEventType = Literal['webhook.endpointDisabled']

WEBHOOK_ENDPOINT_DISABLED_EVENT_EVENT_TYPE_VALUES: set[WebhookEndpointDisabledEventEventType] = { 'webhook.endpointDisabled',  }

def check_webhook_endpoint_disabled_event_event_type(value: str) -> WebhookEndpointDisabledEventEventType:
    if value in WEBHOOK_ENDPOINT_DISABLED_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_ENDPOINT_DISABLED_EVENT_EVENT_TYPE_VALUES!r}")
