from typing import Literal

WebhookColocationCancellationWithdrawnEventEventType = Literal['colocation.cancellation.withdrawn']

WEBHOOK_COLOCATION_CANCELLATION_WITHDRAWN_EVENT_EVENT_TYPE_VALUES: set[WebhookColocationCancellationWithdrawnEventEventType] = { 'colocation.cancellation.withdrawn',  }

def check_webhook_colocation_cancellation_withdrawn_event_event_type(value: str) -> WebhookColocationCancellationWithdrawnEventEventType:
    if value in WEBHOOK_COLOCATION_CANCELLATION_WITHDRAWN_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_COLOCATION_CANCELLATION_WITHDRAWN_EVENT_EVENT_TYPE_VALUES!r}")
