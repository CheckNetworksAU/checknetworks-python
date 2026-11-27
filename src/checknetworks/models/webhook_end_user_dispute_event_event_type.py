from typing import Literal

WebhookEndUserDisputeEventEventType = Literal['endUser.dispute.decided', 'endUser.dispute.raised']

WEBHOOK_END_USER_DISPUTE_EVENT_EVENT_TYPE_VALUES: set[WebhookEndUserDisputeEventEventType] = { 'endUser.dispute.decided', 'endUser.dispute.raised',  }

def check_webhook_end_user_dispute_event_event_type(value: str) -> WebhookEndUserDisputeEventEventType:
    if value in WEBHOOK_END_USER_DISPUTE_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_END_USER_DISPUTE_EVENT_EVENT_TYPE_VALUES!r}")
