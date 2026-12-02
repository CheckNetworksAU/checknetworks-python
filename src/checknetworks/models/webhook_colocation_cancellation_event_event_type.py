from typing import Literal

WebhookColocationCancellationEventEventType = Literal['colocation.cancellationRequested']

WEBHOOK_COLOCATION_CANCELLATION_EVENT_EVENT_TYPE_VALUES: set[WebhookColocationCancellationEventEventType] = { 'colocation.cancellationRequested',  }

def check_webhook_colocation_cancellation_event_event_type(value: str) -> WebhookColocationCancellationEventEventType:
    if value in WEBHOOK_COLOCATION_CANCELLATION_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_COLOCATION_CANCELLATION_EVENT_EVENT_TYPE_VALUES!r}")
