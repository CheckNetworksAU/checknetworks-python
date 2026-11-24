from typing import Literal

WebhookOrderEventDataTo = Literal['Completed', 'Failed', 'InProgress']

WEBHOOK_ORDER_EVENT_DATA_TO_VALUES: set[WebhookOrderEventDataTo] = { 'Completed', 'Failed', 'InProgress',  }

def check_webhook_order_event_data_to(value: str) -> WebhookOrderEventDataTo:
    if value in WEBHOOK_ORDER_EVENT_DATA_TO_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_ORDER_EVENT_DATA_TO_VALUES!r}")
