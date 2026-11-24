from typing import Literal

WebhookAccountEventEventType = Literal['account.reinstated', 'account.suspended']

WEBHOOK_ACCOUNT_EVENT_EVENT_TYPE_VALUES: set[WebhookAccountEventEventType] = { 'account.reinstated', 'account.suspended',  }

def check_webhook_account_event_event_type(value: str) -> WebhookAccountEventEventType:
    if value in WEBHOOK_ACCOUNT_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_ACCOUNT_EVENT_EVENT_TYPE_VALUES!r}")
