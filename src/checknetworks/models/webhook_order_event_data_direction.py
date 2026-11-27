from typing import Literal

WebhookOrderEventDataDirection = Literal['in', 'out']

WEBHOOK_ORDER_EVENT_DATA_DIRECTION_VALUES: set[WebhookOrderEventDataDirection] = { 'in', 'out',  }

def check_webhook_order_event_data_direction(value: str) -> WebhookOrderEventDataDirection:
    if value in WEBHOOK_ORDER_EVENT_DATA_DIRECTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_ORDER_EVENT_DATA_DIRECTION_VALUES!r}")
