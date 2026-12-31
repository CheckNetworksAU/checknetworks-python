from typing import Literal

WebhookEndUserPaymentEventDataSource = Literal['autopay', 'gatewayDashboard', 'online', 'recorded', 'topup']

WEBHOOK_END_USER_PAYMENT_EVENT_DATA_SOURCE_VALUES: set[WebhookEndUserPaymentEventDataSource] = { 'autopay', 'gatewayDashboard', 'online', 'recorded', 'topup',  }

def check_webhook_end_user_payment_event_data_source(value: str) -> WebhookEndUserPaymentEventDataSource:
    if value in WEBHOOK_END_USER_PAYMENT_EVENT_DATA_SOURCE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_END_USER_PAYMENT_EVENT_DATA_SOURCE_VALUES!r}")
