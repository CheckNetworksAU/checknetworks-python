from typing import Literal

WebhookOrderEventDataFrom = Literal['Completed', 'Failed', 'InProgress']

WEBHOOK_ORDER_EVENT_DATA_FROM_VALUES: set[WebhookOrderEventDataFrom] = { 'Completed', 'Failed', 'InProgress',  }

def check_webhook_order_event_data_from(value: str) -> WebhookOrderEventDataFrom:
    if value in WEBHOOK_ORDER_EVENT_DATA_FROM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_ORDER_EVENT_DATA_FROM_VALUES!r}")
