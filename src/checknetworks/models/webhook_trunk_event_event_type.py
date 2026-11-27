from typing import Literal

WebhookTrunkEventEventType = Literal['trunk.down', 'trunk.up']

WEBHOOK_TRUNK_EVENT_EVENT_TYPE_VALUES: set[WebhookTrunkEventEventType] = { 'trunk.down', 'trunk.up',  }

def check_webhook_trunk_event_event_type(value: str) -> WebhookTrunkEventEventType:
    if value in WEBHOOK_TRUNK_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_TRUNK_EVENT_EVENT_TYPE_VALUES!r}")
