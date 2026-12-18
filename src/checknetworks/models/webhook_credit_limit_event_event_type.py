from typing import Literal

WebhookCreditLimitEventEventType = Literal['credit.limitChanged']

WEBHOOK_CREDIT_LIMIT_EVENT_EVENT_TYPE_VALUES: set[WebhookCreditLimitEventEventType] = { 'credit.limitChanged',  }

def check_webhook_credit_limit_event_event_type(value: str) -> WebhookCreditLimitEventEventType:
    if value in WEBHOOK_CREDIT_LIMIT_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_CREDIT_LIMIT_EVENT_EVENT_TYPE_VALUES!r}")
