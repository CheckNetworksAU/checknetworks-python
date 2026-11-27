from typing import Literal

WebhookPaymentEventDataSource = Literal['charge', 'topup']

WEBHOOK_PAYMENT_EVENT_DATA_SOURCE_VALUES: set[WebhookPaymentEventDataSource] = { 'charge', 'topup',  }

def check_webhook_payment_event_data_source(value: str) -> WebhookPaymentEventDataSource:
    if value in WEBHOOK_PAYMENT_EVENT_DATA_SOURCE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_PAYMENT_EVENT_DATA_SOURCE_VALUES!r}")
