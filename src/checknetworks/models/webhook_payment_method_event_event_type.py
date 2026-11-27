from typing import Literal

WebhookPaymentMethodEventEventType = Literal['paymentMethod.expiring']

WEBHOOK_PAYMENT_METHOD_EVENT_EVENT_TYPE_VALUES: set[WebhookPaymentMethodEventEventType] = { 'paymentMethod.expiring',  }

def check_webhook_payment_method_event_event_type(value: str) -> WebhookPaymentMethodEventEventType:
    if value in WEBHOOK_PAYMENT_METHOD_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_PAYMENT_METHOD_EVENT_EVENT_TYPE_VALUES!r}")
