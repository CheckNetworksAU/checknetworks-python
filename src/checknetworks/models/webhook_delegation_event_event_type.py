from typing import Literal

WebhookDelegationEventEventType = Literal['delegation.used']

WEBHOOK_DELEGATION_EVENT_EVENT_TYPE_VALUES: set[WebhookDelegationEventEventType] = { 'delegation.used',  }

def check_webhook_delegation_event_event_type(value: str) -> WebhookDelegationEventEventType:
    if value in WEBHOOK_DELEGATION_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_DELEGATION_EVENT_EVENT_TYPE_VALUES!r}")
