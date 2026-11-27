from typing import Literal

WebhookCreditEventEventType = Literal['credit.callsBlocked', 'credit.callsRestored', 'credit.thresholdReached']

WEBHOOK_CREDIT_EVENT_EVENT_TYPE_VALUES: set[WebhookCreditEventEventType] = { 'credit.callsBlocked', 'credit.callsRestored', 'credit.thresholdReached',  }

def check_webhook_credit_event_event_type(value: str) -> WebhookCreditEventEventType:
    if value in WEBHOOK_CREDIT_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_CREDIT_EVENT_EVENT_TYPE_VALUES!r}")
