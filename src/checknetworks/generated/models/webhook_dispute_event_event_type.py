from typing import Literal

WebhookDisputeEventEventType = Literal['dispute.decided', 'dispute.raised']

WEBHOOK_DISPUTE_EVENT_EVENT_TYPE_VALUES: set[WebhookDisputeEventEventType] = { 'dispute.decided', 'dispute.raised',  }

def check_webhook_dispute_event_event_type(value: str) -> WebhookDisputeEventEventType:
    if value in WEBHOOK_DISPUTE_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_DISPUTE_EVENT_EVENT_TYPE_VALUES!r}")
