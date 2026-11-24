from typing import Literal

WebhookPaymentEventEventType = Literal['payment.failed', 'payment.reversed', 'payment.succeeded']

WEBHOOK_PAYMENT_EVENT_EVENT_TYPE_VALUES: set[WebhookPaymentEventEventType] = { 'payment.failed', 'payment.reversed', 'payment.succeeded',  }

def check_webhook_payment_event_event_type(value: str) -> WebhookPaymentEventEventType:
    if value in WEBHOOK_PAYMENT_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_PAYMENT_EVENT_EVENT_TYPE_VALUES!r}")
