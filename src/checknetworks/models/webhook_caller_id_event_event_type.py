from typing import Literal

WebhookCallerIdEventEventType = Literal['callerId.statusChanged']

WEBHOOK_CALLER_ID_EVENT_EVENT_TYPE_VALUES: set[WebhookCallerIdEventEventType] = { 'callerId.statusChanged',  }

def check_webhook_caller_id_event_event_type(value: str) -> WebhookCallerIdEventEventType:
    if value in WEBHOOK_CALLER_ID_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_CALLER_ID_EVENT_EVENT_TYPE_VALUES!r}")
