from typing import Literal

WebhookDegradationEventEventType = Literal['degradation.closed', 'degradation.opened', 'degradation.updated']

WEBHOOK_DEGRADATION_EVENT_EVENT_TYPE_VALUES: set[WebhookDegradationEventEventType] = { 'degradation.closed', 'degradation.opened', 'degradation.updated',  }

def check_webhook_degradation_event_event_type(value: str) -> WebhookDegradationEventEventType:
    if value in WEBHOOK_DEGRADATION_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_DEGRADATION_EVENT_EVENT_TYPE_VALUES!r}")
