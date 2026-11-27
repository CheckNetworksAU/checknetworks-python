from typing import Literal

WebhookOrderEventEventType = Literal['order.statusChanged']

WEBHOOK_ORDER_EVENT_EVENT_TYPE_VALUES: set[WebhookOrderEventEventType] = { 'order.statusChanged',  }

def check_webhook_order_event_event_type(value: str) -> WebhookOrderEventEventType:
    if value in WEBHOOK_ORDER_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_ORDER_EVENT_EVENT_TYPE_VALUES!r}")
