from typing import Literal

WebhookEndUserPaymentEventEventType = Literal['endUser.payment.failed', 'endUser.payment.received']

WEBHOOK_END_USER_PAYMENT_EVENT_EVENT_TYPE_VALUES: set[WebhookEndUserPaymentEventEventType] = { 'endUser.payment.failed', 'endUser.payment.received',  }

def check_webhook_end_user_payment_event_event_type(value: str) -> WebhookEndUserPaymentEventEventType:
    if value in WEBHOOK_END_USER_PAYMENT_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_END_USER_PAYMENT_EVENT_EVENT_TYPE_VALUES!r}")
