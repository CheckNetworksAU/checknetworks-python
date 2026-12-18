from typing import Literal

WebhookInterconnectEventEventType = Literal['interconnect.down', 'interconnect.up']

WEBHOOK_INTERCONNECT_EVENT_EVENT_TYPE_VALUES: set[WebhookInterconnectEventEventType] = { 'interconnect.down', 'interconnect.up',  }

def check_webhook_interconnect_event_event_type(value: str) -> WebhookInterconnectEventEventType:
    if value in WEBHOOK_INTERCONNECT_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_INTERCONNECT_EVENT_EVENT_TYPE_VALUES!r}")
