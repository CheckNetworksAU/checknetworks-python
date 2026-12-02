from typing import Literal

WebhookNumberOrderEventDataStatus = Literal['completed', 'failed']

WEBHOOK_NUMBER_ORDER_EVENT_DATA_STATUS_VALUES: set[WebhookNumberOrderEventDataStatus] = { 'completed', 'failed',  }

def check_webhook_number_order_event_data_status(value: str) -> WebhookNumberOrderEventDataStatus:
    if value in WEBHOOK_NUMBER_ORDER_EVENT_DATA_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_NUMBER_ORDER_EVENT_DATA_STATUS_VALUES!r}")
