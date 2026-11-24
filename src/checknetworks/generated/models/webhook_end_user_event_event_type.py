from typing import Literal

WebhookEndUserEventEventType = Literal['endUser.created', 'endUser.reactivated', 'endUser.suspended', 'endUser.updated']

WEBHOOK_END_USER_EVENT_EVENT_TYPE_VALUES: set[WebhookEndUserEventEventType] = { 'endUser.created', 'endUser.reactivated', 'endUser.suspended', 'endUser.updated',  }

def check_webhook_end_user_event_event_type(value: str) -> WebhookEndUserEventEventType:
    if value in WEBHOOK_END_USER_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_END_USER_EVENT_EVENT_TYPE_VALUES!r}")
