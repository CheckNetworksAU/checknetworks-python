from typing import Literal

WebhookEndUserSpendEventEventType = Literal['endUser.spendThreshold']

WEBHOOK_END_USER_SPEND_EVENT_EVENT_TYPE_VALUES: set[WebhookEndUserSpendEventEventType] = { 'endUser.spendThreshold',  }

def check_webhook_end_user_spend_event_event_type(value: str) -> WebhookEndUserSpendEventEventType:
    if value in WEBHOOK_END_USER_SPEND_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_END_USER_SPEND_EVENT_EVENT_TYPE_VALUES!r}")
